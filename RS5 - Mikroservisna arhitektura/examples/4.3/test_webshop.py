import sqlite3
import tempfile
import unittest
from contextlib import AsyncExitStack, closing
from importlib.util import find_spec
from pathlib import Path
from unittest.mock import patch

from aiohttp.test_utils import TestClient, TestServer

from katalog_servis import katalog_servis
from narucivanje_servis import narucivanje_servis
from placanje_servis import placanje_servis


async def pokreni_http_webshop(stack, katalog, narudzbe, placanja, *, izgubi_prvi_odgovor=False):
    katalog_http = await stack.enter_async_context(TestClient(TestServer(
        katalog_servis.napravi_app(katalog)
    )))
    placanje_http = await stack.enter_async_context(TestClient(TestServer(
        placanje_servis.napravi_app(placanja, izgubi_prvi_odgovor=izgubi_prvi_odgovor)
    )))
    stack.enter_context(patch.multiple(
        narucivanje_servis,
        KATALOG_URL=str(katalog_http.make_url("/")).rstrip("/"),
        PLACANJE_URL=str(placanje_http.make_url("/")).rstrip("/"),
    ))
    narudzbe_http = await stack.enter_async_context(TestClient(TestServer(
        narucivanje_servis.napravi_app(narudzbe)
    )))
    return katalog_http, narudzbe_http, placanje_http


class WebshopTest(unittest.IsolatedAsyncioTestCase):
    async def test_vlasnistvo_nad_podacima(self):
        async with AsyncExitStack() as stack:
            direktorij = Path(stack.enter_context(tempfile.TemporaryDirectory()))
            katalog = stack.enter_context(closing(sqlite3.connect(direktorij / "katalog.db")))
            narudzbe = stack.enter_context(closing(sqlite3.connect(direktorij / "narudzbe.db")))
            placanja = stack.enter_context(closing(sqlite3.connect(direktorij / "placanja.db")))

            katalog_http, narudzbe_http, placanje_http = await pokreni_http_webshop(
                stack, katalog, narudzbe, placanja,
            )

            stavka = {"proizvod_id": 7, "kolicina": 2}
            odgovor = await narudzbe_http.post("/narudzbe", json=stavka)
            self.assertEqual(odgovor.status, 201)
            narudzba = await odgovor.json()
            self.assertEqual(narudzba["ukupno_eur"], 80)
            ruta_narudzbe = odgovor.headers["Location"]

            odgovor = await placanje_http.get(f"/placanja/{narudzba['placanje_id']}")
            self.assertEqual(odgovor.status, 200)
            self.assertEqual((await odgovor.json())["status"], "placeno")
            odgovor = await placanje_http.post("/placanja", json={
                "narudzba_id": narudzba["narudzba_id"], "iznos_eur": 80,
            })
            self.assertEqual(odgovor.status, 200)
            self.assertEqual((await odgovor.json())["placanje_id"], narudzba["placanje_id"])

            with katalog:
                katalog.execute("UPDATE proizvodi SET cijena_eur = 45 WHERE id = 7")
            odgovor = await katalog_http.get("/proizvodi/7")
            self.assertEqual((await odgovor.json())["cijena_eur"], 45)
            odgovor = await narudzbe_http.post("/narudzbe", json=stavka)
            self.assertEqual((await odgovor.json())["ukupno_eur"], 90)

            await placanje_http.close()
            odgovor = await narudzbe_http.post("/narudzbe", json=stavka)
            self.assertEqual(odgovor.status, 202)
            spremljena = await narudzbe_http.get(odgovor.headers["Location"])
            self.assertIsNone((await spremljena.json())["placanje_id"])

            await katalog_http.close()
            odgovor = await narudzbe_http.get(ruta_narudzbe)
            self.assertEqual(odgovor.status, 200)
            self.assertEqual((await odgovor.json())["ukupno_eur"], 80)
            odgovor = await narudzbe_http.post("/narudzbe", json=stavka)
            self.assertEqual(odgovor.status, 503)

            for baza, tablica, broj in (
                (katalog, "proizvodi", 1),
                (narudzbe, "narudzbe", 3),
                (placanja, "placanja", 2),
            ):
                sadrzaj = baza.execute("SELECT name FROM sqlite_master WHERE type = 'table'")
                self.assertEqual([red[0] for red in sadrzaj], [tablica])
                self.assertEqual(baza.execute(f"SELECT COUNT(*) FROM {tablica}").fetchone()[0], broj)

    async def test_izgubljen_odgovor_nakon_uplate(self):
        async with AsyncExitStack() as stack:
            katalog = stack.enter_context(closing(sqlite3.connect(":memory:")))
            narudzbe = stack.enter_context(closing(sqlite3.connect(":memory:")))
            direktorij = Path(stack.enter_context(tempfile.TemporaryDirectory()))
            placanja = stack.enter_context(closing(sqlite3.connect(direktorij / "placanja.db")))
            _, narudzbe_http, placanje_http = await pokreni_http_webshop(
                stack, katalog, narudzbe, placanja, izgubi_prvi_odgovor=True,
            )
            stavka = {"proizvod_id": 7, "kolicina": 2}
            odgovor = await narudzbe_http.post("/narudzbe", json=stavka)
            self.assertEqual(odgovor.status, 202)
            prva = await odgovor.json()
            ruta_prve = odgovor.headers["Location"]
            self.assertIsNone(prva["placanje_id"])
            self.assertEqual(prva["ukupno_eur"], 80)

            # Druga veza vidi samo potvrđene upise, jednako kao sqlite3 u vježbi.
            pregled = stack.enter_context(closing(sqlite3.connect(direktorij / "placanja.db")))
            pregled_uplata = """
                SELECT narudzba_id, placanje_id, iznos_eur, status
                FROM placanja ORDER BY narudzba_id
            """
            uplate = pregled.execute(pregled_uplata).fetchall()
            self.assertEqual(len(uplate), 1)
            id_prve_uplate = uplate[0][1]
            self.assertEqual(uplate[0], (prva["narudzba_id"], id_prve_uplate, 80, "placeno"))

            uplata = {"narudzba_id": prva["narudzba_id"], "iznos_eur": 80}
            odgovor = await placanje_http.post("/placanja", json=uplata)
            self.assertEqual(odgovor.status, 200)
            self.assertEqual((await odgovor.json())["placanje_id"], id_prve_uplate)
            odgovor = await placanje_http.post("/placanja", json={**uplata, "iznos_eur": 81})
            self.assertEqual(odgovor.status, 409)
            self.assertEqual(pregled.execute(pregled_uplata).fetchall(), uplate)

            odgovor = await narudzbe_http.post("/narudzbe", json=stavka)
            self.assertEqual(odgovor.status, 201)
            druga = await odgovor.json()
            self.assertNotEqual(druga["narudzba_id"], prva["narudzba_id"])
            self.assertNotEqual(druga["placanje_id"], id_prve_uplate)
            self.assertEqual(pregled.execute(pregled_uplata).fetchall(), [
                uplate[0], (druga["narudzba_id"], druga["placanje_id"], 80, "placeno"),
            ])
            spremljena = await narudzbe_http.get(ruta_prve)
            self.assertEqual(spremljena.status, 200)
            self.assertIsNone((await spremljena.json())["placanje_id"])

    async def test_pracenje_placanja_preko_websocketa(self):
        await self.provjeri_pracenje(koristi_grpc=False)

    @unittest.skipUnless(
        find_spec("grpc") and find_spec("protokoli") and find_spec("protokoli.placanje_pb2_grpc"),
        "Za gRPC test generirajte module iz ../5.5/protokoli/placanje.proto prema uputama iz 5.5.",
    )
    async def test_grpc_naplata_i_websocket_status(self):
        await self.provjeri_pracenje(koristi_grpc=True)

    async def provjeri_pracenje(self, *, koristi_grpc):
        async with AsyncExitStack() as stack:
            katalog = stack.enter_context(closing(sqlite3.connect(":memory:")))
            narudzbe = stack.enter_context(closing(sqlite3.connect(":memory:")))
            placanja = stack.enter_context(closing(sqlite3.connect(":memory:")))

            katalog_http = await stack.enter_async_context(TestClient(TestServer(
                katalog_servis.napravi_app(katalog)
            )))
            app_placanja = placanje_servis.napravi_app(
                placanja, pracenje=not koristi_grpc,
                grpc_adresa="127.0.0.1:0" if koristi_grpc else None,
            )
            placanje_http = await stack.enter_async_context(TestClient(TestServer(app_placanja)))
            grpc_adresa = (
                f"127.0.0.1:{app_placanja[placanje_servis.KLJUC_GRPC_PORTA]}" if koristi_grpc else None
            )
            stack.enter_context(patch.multiple(
                narucivanje_servis,
                KATALOG_URL=str(katalog_http.make_url("/")).rstrip("/"),
                PLACANJE_URL=(
                    str(placanje_http.make_url("/pogresna-ruta")).rstrip("/")
                    if koristi_grpc else str(placanje_http.make_url("/")).rstrip("/")
                ),
            ))
            narudzbe_http = await stack.enter_async_context(TestClient(TestServer(
                narucivanje_servis.napravi_app(narudzbe, grpc_adresa=grpc_adresa)
            )))

            stranica = await narudzbe_http.get("/")
            self.assertEqual(stranica.status, 200)
            self.assertIn("new WebSocket", await stranica.text())

            odgovor = await narudzbe_http.post("/narudzbe", json={"proizvod_id": 7, "kolicina": 2})
            self.assertEqual(odgovor.status, 201)
            narudzba = await odgovor.json()
            self.assertEqual(narudzba["ukupno_eur"], 80)
            placanje_id = narudzba["placanje_id"]

            ws_ruta = f"/ws/placanja/{placanje_id}"
            podaci = {"placanje_id": placanje_id, "iznos_eur": 80, "status": "na_cekanju"}
            async with placanje_http.ws_connect(ws_ruta) as ws:
                self.assertEqual(await ws.receive_json(timeout=2), podaci)
                potvrda = await placanje_http.post(f"/placanja/{placanje_id}/potvrdi")
                self.assertEqual(potvrda.status, 200)
                podaci["status"] = "placeno"
                self.assertEqual(await ws.receive_json(timeout=2), podaci)

            spremljeno = await placanje_http.get(f"/placanja/{placanje_id}")
            self.assertEqual(await spremljeno.json(), podaci)
            async with placanje_http.ws_connect(ws_ruta) as ws:
                self.assertEqual(await ws.receive_json(timeout=2), podaci)
