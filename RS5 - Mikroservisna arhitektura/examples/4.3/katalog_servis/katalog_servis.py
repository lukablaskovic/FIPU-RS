import sqlite3
from contextlib import closing
from pathlib import Path

from aiohttp import web

BAZA = Path(__file__).with_name("katalog.db")
KLJUC_BAZE = web.AppKey("baza", sqlite3.Connection)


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
    with baza:
        baza.execute("""
            CREATE TABLE IF NOT EXISTS proizvodi (
                id INTEGER PRIMARY KEY,
                naziv TEXT NOT NULL,
                cijena_eur INTEGER NOT NULL CHECK (cijena_eur > 0)
            )
        """)
        baza.execute(
            "INSERT OR IGNORE INTO proizvodi VALUES (?, ?, ?)",
            (7, "Tipkovnica", 40),
        )

    app = web.Application()
    app[KLJUC_BAZE] = baza
    app.router.add_get(r"/proizvodi/{id:[0-9]{1,18}}", dohvati_proizvod)
    return app


if __name__ == "__main__":
    with closing(sqlite3.connect(BAZA)) as baza:
        web.run_app(napravi_app(baza), host="127.0.0.1", port=8080)
