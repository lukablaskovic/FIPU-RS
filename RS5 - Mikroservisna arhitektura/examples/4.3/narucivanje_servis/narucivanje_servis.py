import argparse
import sqlite3
from collections.abc import Callable
from contextlib import closing
from pathlib import Path

from aiohttp import ClientError, ClientSession, ClientTimeout, web

BAZA = Path(__file__).with_name("narudzbe.db")
STRANICA = Path(__file__).resolve().parents[2] / "5.4" / "pracenje.html"
KATALOG_URL = "http://127.0.0.1:8080"
PLACANJE_URL = "http://127.0.0.1:8082"
KLJUC_BAZE = web.AppKey("baza", sqlite3.Connection)
KLJUC_SESIJE = web.AppKey("sesija", ClientSession)
KLJUC_GRPC_ADRESE = web.AppKey("grpc_adresa", str)
KLJUC_RPC_POZIVA = web.AppKey("rpc_kreiraj_placanje", Callable)


async def http_sesija(app):
    async with ClientSession(timeout=ClientTimeout(total=3)) as sesija:
        app[KLJUC_SESIJE] = sesija
        yield


async def grpc_klijent(app):
    import grpc
    from protokoli import placanje_pb2, placanje_pb2_grpc

    async with grpc.aio.insecure_channel(app[KLJUC_GRPC_ADRESE]) as kanal:
        stub = placanje_pb2_grpc.PlacanjeStub(kanal)

        async def kreiraj_placanje(narudzba_id, iznos_eur):
            zahtjev = placanje_pb2.ZahtjevZaPlacanje(
                narudzba_id=narudzba_id, iznos_eur=iznos_eur,
            )
            try:
                potvrda = await stub.KreirajPlacanje(zahtjev, timeout=3)
            except grpc.aio.AioRpcError:
                return None
            return potvrda.placanje_id

        app[KLJUC_RPC_POZIVA] = kreiraj_placanje
        yield


async def kreiraj_placanje_http(sesija, narudzba_id, iznos_eur):
    try:
        async with sesija.post(
            f"{PLACANJE_URL}/placanja",
            json={"narudzba_id": narudzba_id, "iznos_eur": iznos_eur},
        ) as odgovor:
            odgovor.raise_for_status()
            return (await odgovor.json())["placanje_id"]
    except (ClientError, TimeoutError):
        return None


async def stranica_pracenja(request):
    return web.FileResponse(STRANICA)


async def kreiraj_narudzbu(request):
    try:
        podaci = await request.json()
        proizvod_id = podaci["proizvod_id"]
        kolicina = podaci["kolicina"]
    except (ValueError, KeyError, TypeError):
        raise web.HTTPBadRequest(text="Pošaljite proizvod_id i kolicina.")

    if type(proizvod_id) is not int or not 1 <= proizvod_id < 10**18:
        raise web.HTTPBadRequest(text="Identifikator proizvoda mora biti pozitivan cijeli broj.")
    if type(kolicina) is not int or not 1 <= kolicina <= 1000:
        raise web.HTTPBadRequest(text="Količina mora biti cijeli broj od 1 do 1000.")

    sesija = request.app[KLJUC_SESIJE]
    try:
        async with sesija.get(f"{KATALOG_URL}/proizvodi/{proizvod_id}") as odgovor:
            if odgovor.status == 404:
                raise web.HTTPNotFound(text="Proizvod ne postoji.")
            odgovor.raise_for_status()
            proizvod = await odgovor.json()
    except (ClientError, TimeoutError):
        raise web.HTTPServiceUnavailable(text="Katalog trenutačno nije dostupan.")

    cijena = proizvod["cijena_eur"]
    ukupno = kolicina * cijena
    if ukupno >= 2**63:
        raise web.HTTPBadRequest(text="Ukupan iznos je prevelik.")

    baza = request.app[KLJUC_BAZE]
    with baza:
        upis = baza.execute(
            """
            INSERT INTO narudzbe (proizvod_id, kolicina, jedinicna_cijena_eur, ukupno_eur)
            VALUES (?, ?, ?, ?)
            """,
            (proizvod_id, kolicina, cijena, ukupno),
        )
        narudzba_id = upis.lastrowid

    rpc = request.app.get(KLJUC_RPC_POZIVA)
    if rpc is None:
        placanje_id = await kreiraj_placanje_http(sesija, narudzba_id, ukupno)
    else:
        placanje_id = await rpc(narudzba_id, ukupno)

    # shortcut: ponovni pokušaj naplate ostaje za primjer s oporavkom.
    status = 202 if placanje_id is None else 201
    if placanje_id is not None:
        with baza:
            baza.execute(
                "UPDATE narudzbe SET placanje_id = ? WHERE narudzba_id = ?",
                (placanje_id, narudzba_id),
            )

    return web.json_response(
        {"narudzba_id": narudzba_id, "ukupno_eur": ukupno, "placanje_id": placanje_id},
        status=status,
        headers={"Location": f"/narudzbe/{narudzba_id}"},
    )


async def dohvati_narudzbu(request):
    narudzba = request.app[KLJUC_BAZE].execute(
        "SELECT * FROM narudzbe WHERE narudzba_id = ?",
        (int(request.match_info["id"]),),
    ).fetchone()
    if narudzba is None:
        raise web.HTTPNotFound(text="Narudžba ne postoji.")
    return web.json_response(dict(narudzba))


def napravi_app(baza, *, grpc_adresa=None):
    baza.row_factory = sqlite3.Row
    with baza:
        baza.execute("""
            CREATE TABLE IF NOT EXISTS narudzbe (
                narudzba_id INTEGER PRIMARY KEY,
                proizvod_id INTEGER NOT NULL,
                kolicina INTEGER NOT NULL,
                jedinicna_cijena_eur INTEGER NOT NULL,
                ukupno_eur INTEGER NOT NULL,
                placanje_id INTEGER
            )
        """)

    app = web.Application()
    app[KLJUC_BAZE] = baza
    app.cleanup_ctx.append(http_sesija)
    if grpc_adresa is not None:
        app[KLJUC_GRPC_ADRESE] = grpc_adresa
        app.cleanup_ctx.append(grpc_klijent)
    app.router.add_get("/", stranica_pracenja)
    app.router.add_post("/narudzbe", kreiraj_narudzbu)
    app.router.add_get(r"/narudzbe/{id:[0-9]{1,18}}", dohvati_narudzbu)
    return app


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="FIPU Webshop – Naručivanje")
    parser.add_argument("--grpc", action="store_true", help="Pozovi Plaćanje kroz gRPC.")
    args = parser.parse_args()
    with closing(sqlite3.connect(BAZA)) as baza:
        app = napravi_app(baza, grpc_adresa="127.0.0.1:50051" if args.grpc else None)
        web.run_app(app, host="127.0.0.1", port=8081)
