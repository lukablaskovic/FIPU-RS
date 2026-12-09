import sqlite3
from contextlib import closing
from pathlib import Path

mapa = Path(__file__).resolve().parent

for naziv in ("katalog_vjezba", "katalog", "narudzbe", "placanja"):
    podmapa = mapa / naziv
    putanja = podmapa / f"{naziv}.db"
    naredbe = (podmapa / "izradi_bazu.sql").read_text(encoding="utf-8")
    with closing(sqlite3.connect(putanja)) as baza:
        baza.executescript(naredbe)
    print(putanja)
