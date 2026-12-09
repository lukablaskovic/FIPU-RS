import sqlite3
from pathlib import Path

baza = sqlite3.connect(Path(__file__).with_name("katalog_vjezba.db"))
try:
    proizvod = baza.execute(
        "SELECT naziv, cijena_eur FROM proizvodi WHERE id = ?",
        (7,),
    ).fetchone()

    print(proizvod)  # ('Tipkovnica', 40)
finally:
    baza.close()
