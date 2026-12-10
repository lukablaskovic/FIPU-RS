import sqlite3
from contextlib import closing
from pathlib import Path

from aiohttp import web

BAZA = Path(__file__).with_name("katalog.db")
KLJUC_BAZE = web.AppKey("baza", sqlite3.Connection)


async def dohvati_katalog(request):
    proizvodi = request.app[KLJUC_BAZE].execute(
        "SELECT id, naziv, cijena_eur FROM proizvodi ORDER BY id"
    )
    return web.json_response([dict(proizvod) for proizvod in proizvodi])


async def dohvati_proizvod(request):
    proizvod = request.app[KLJUC_BAZE].execute(
        "SELECT id, naziv, cijena_eur FROM proizvodi WHERE id = ?",
        (int(request.match_info["id"]),),
    ).fetchone()
    if proizvod is None:
        raise web.HTTPNotFound(text="Proizvod ne postoji.")
    return web.json_response(dict(proizvod))


def napravi_app(baza):
    baza.row_factory = sqlite3.Row
    sql = Path(__file__).with_name("izradi_katalog_bazu.sql")
    baza.executescript(sql.read_text(encoding="utf-8"))

    app = web.Application()
    app[KLJUC_BAZE] = baza
    app.router.add_get("/proizvodi", dohvati_katalog)
    app.router.add_get(r"/proizvodi/{id:[0-9]{1,18}}", dohvati_proizvod)
    return app


if __name__ == "__main__":
    with closing(sqlite3.connect(BAZA)) as baza:
        web.run_app(napravi_app(baza), host="127.0.0.1", port=8080)
