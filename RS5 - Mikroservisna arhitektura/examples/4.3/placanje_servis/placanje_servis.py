import argparse
import sqlite3
from contextlib import closing, suppress
from pathlib import Path

from aiohttp import WSCloseCode, web

BAZA = Path(__file__).with_name("placanja.db")
KLJUC_BAZE = web.AppKey("baza", sqlite3.Connection)
KLJUC_POCETNOG_STATUSA = web.AppKey("pocetni_status", str)
KLJUC_WEBSOCKET_VEZA = web.AppKey("websocket_veze", dict)
KLJUC_GRPC_ADRESE = web.AppKey("grpc_adresa", str)
KLJUC_GRPC_PORTA = web.AppKey("grpc_port", int)


def spremi_placanje(baza, narudzba_id, iznos, status):
    with baza:
        # shortcut: ovo je simulacija naplate, za stvarnu naplatu potreban je pružatelj usluge.
        upis = baza.execute(
            """
            INSERT INTO placanja (narudzba_id, iznos_eur, status)
            VALUES (?, ?, ?)
            ON CONFLICT (narudzba_id) DO NOTHING
            """,
            (narudzba_id, iznos, status),
        )
        placanje = baza.execute(
            "SELECT placanje_id, iznos_eur, status FROM placanja WHERE narudzba_id = ?",
            (narudzba_id,),
        ).fetchone()
        if placanje["iznos_eur"] != iznos:
            raise ValueError("Narudžba već ima plaćanje s drugim iznosom.")

    return dict(placanje), upis.rowcount == 1


async def kreiraj_placanje(request):
    try:
        podaci = await request.json()
        narudzba_id = podaci["narudzba_id"]
        iznos = podaci["iznos_eur"]
    except (ValueError, KeyError, TypeError):
        raise web.HTTPBadRequest(text="Pošaljite narudzba_id i iznos_eur.")

    if any(type(broj) is not int or not 1 <= broj < 2**63 for broj in (narudzba_id, iznos)):
        raise web.HTTPBadRequest(text="Broj narudžbe i iznos moraju biti pozitivni cijeli brojevi.")

    try:
        placanje, stvoreno = spremi_placanje(
            request.app[KLJUC_BAZE], narudzba_id, iznos, request.app[KLJUC_POCETNOG_STATUSA],
        )
    except ValueError as greska:
        raise web.HTTPConflict(text=str(greska))

    return web.json_response(placanje, status=201 if stvoreno else 200)


def procitaj_placanje(baza, placanje_id):
    placanje = baza.execute(
        "SELECT placanje_id, iznos_eur, status FROM placanja WHERE placanje_id = ?",
        (placanje_id,),
    ).fetchone()
    if placanje is None:
        raise web.HTTPNotFound(text="Plaćanje ne postoji.")
    return dict(placanje)


async def dohvati_placanje(request):
    placanje = procitaj_placanje(request.app[KLJUC_BAZE], int(request.match_info["id"]))
    return web.json_response(placanje)


async def potvrdi_placanje(request):
    placanje_id = int(request.match_info["id"])
    baza = request.app[KLJUC_BAZE]
    with baza:
        baza.execute("UPDATE placanja SET status = 'placeno' WHERE placanje_id = ?", (placanje_id,))
        placanje = procitaj_placanje(baza, placanje_id)

    for ws in tuple(request.app[KLJUC_WEBSOCKET_VEZA].get(placanje_id, ())):
        with suppress(ConnectionError):
            await ws.send_json(placanje)

    return web.json_response(placanje)


async def prati_placanje(request):
    placanje_id = int(request.match_info["id"])
    baza = request.app[KLJUC_BAZE]
    procitaj_placanje(baza, placanje_id)

    ws = web.WebSocketResponse(heartbeat=30)
    await ws.prepare(request)
    aktivne = request.app[KLJUC_WEBSOCKET_VEZA]
    veze = aktivne.setdefault(placanje_id, set())
    veze.add(ws)
    try:
        await ws.send_json(procitaj_placanje(baza, placanje_id))
        async for _ in ws:
            pass
    except ConnectionError:
        pass
    finally:
        veze.discard(ws)
        if not veze:
            del aktivne[placanje_id]
    return ws


async def zatvori_websockete(app):
    for veze in tuple(app[KLJUC_WEBSOCKET_VEZA].values()):
        for ws in tuple(veze):
            await ws.close(code=WSCloseCode.GOING_AWAY)


async def grpc_posluzitelj(app):
    import grpc
    from protokoli import placanje_pb2, placanje_pb2_grpc

    class Placanje(placanje_pb2_grpc.PlacanjeServicer):
        async def KreirajPlacanje(self, request, context):
            if request.narudzba_id <= 0 or request.iznos_eur <= 0:
                await context.abort(grpc.StatusCode.INVALID_ARGUMENT, "Očekuju se pozitivni brojevi.")

            try:
                placanje, _ = spremi_placanje(
                    app[KLJUC_BAZE], request.narudzba_id, request.iznos_eur, "na_cekanju",
                )
            except ValueError as greska:
                await context.abort(grpc.StatusCode.ALREADY_EXISTS, str(greska))

            return placanje_pb2.PotvrdaPlacanja(**placanje)

    server = grpc.aio.server()
    placanje_pb2_grpc.add_PlacanjeServicer_to_server(Placanje(), server)
    app[KLJUC_GRPC_PORTA] = server.add_insecure_port(app[KLJUC_GRPC_ADRESE])
    await server.start()
    try:
        yield
    finally:
        await server.stop(0)


def napravi_app(baza, *, pracenje=False, grpc_adresa=None, izgubi_prvi_odgovor=False):
    baza.row_factory = sqlite3.Row
    with baza:
        baza.execute("""
            CREATE TABLE IF NOT EXISTS placanja (
                placanje_id INTEGER PRIMARY KEY,
                narudzba_id INTEGER NOT NULL UNIQUE,
                iznos_eur INTEGER NOT NULL CHECK (iznos_eur > 0),
                status TEXT NOT NULL
            )
        """)

    app = web.Application()
    app[KLJUC_BAZE] = baza
    app[KLJUC_POCETNOG_STATUSA] = "na_cekanju" if pracenje else "placeno"
    app[KLJUC_WEBSOCKET_VEZA] = {}
    if grpc_adresa is not None:
        app[KLJUC_GRPC_ADRESE] = grpc_adresa
        app.cleanup_ctx.append(grpc_posluzitelj)
    app.on_shutdown.append(zatvori_websockete)

    async def kreiraj_placanje_s_prekidom(request):
        nonlocal izgubi_prvi_odgovor
        odgovor = await kreiraj_placanje(request)
        if izgubi_prvi_odgovor and odgovor.status == 201:
            # Upis je potvrđen, a aiohttp još nije poslao odgovor.
            izgubi_prvi_odgovor = False
            veza = request.transport
            if veza is not None:
                veza.abort()
        return odgovor

    obradi_uplatu = kreiraj_placanje_s_prekidom if izgubi_prvi_odgovor else kreiraj_placanje
    app.router.add_post("/placanja", obradi_uplatu)
    app.router.add_get(r"/placanja/{id:[0-9]{1,18}}", dohvati_placanje)
    app.router.add_post(r"/placanja/{id:[0-9]{1,18}}/potvrdi", potvrdi_placanje)
    app.router.add_get(r"/ws/placanja/{id:[0-9]{1,18}}", prati_placanje)
    return app


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="FIPU Webshop – Plaćanje")
    parser.add_argument("--pracenje", action="store_true", help="Ostavi HTTP plaćanja na čekanju.")
    parser.add_argument("--grpc", action="store_true", help="Pokreni i gRPC poslužitelj.")
    parser.add_argument(
        "--izgubi-prvi-odgovor", action="store_true",
        help="Prekini HTTP vezu nakon spremanja prve nove uplate.",
    )
    args = parser.parse_args()
    with closing(sqlite3.connect(BAZA)) as baza:
        app = napravi_app(
            baza, pracenje=args.pracenje, grpc_adresa="127.0.0.1:50051" if args.grpc else None,
            izgubi_prvi_odgovor=args.izgubi_prvi_odgovor,
        )
        web.run_app(app, host="127.0.0.1", port=8082)
