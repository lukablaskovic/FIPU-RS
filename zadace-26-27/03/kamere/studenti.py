import base64
import hmac
import sqlite3
from contextlib import closing
from pathlib import Path


def initialize_students(path: Path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS studenti (
                unipu_email TEXT PRIMARY KEY,
                lozinka_hash BLOB NOT NULL
            )
        """)


def password_hash(key: bytes, email: str, password: str) -> bytes:
    return hmac.digest(key, f"provjera:{email}:{password}".encode(), "sha256")


def register_student(path: Path, key: bytes, email: str) -> str | None:
    # Tajni ključ i adresa daju istih šest pseudoslučajnih znakova pri svakoj registraciji.
    digest = hmac.digest(key, f"registracija:{email}".encode(), "sha256")
    password = base64.b32encode(digest).decode("ascii")[:6]
    with closing(sqlite3.connect(path)) as db, db:
        inserted = db.execute(
            "INSERT INTO studenti (unipu_email, lozinka_hash) VALUES (?, ?) "
            "ON CONFLICT(unipu_email) DO NOTHING",
            (email, password_hash(key, email, password)),
        )
    return password if inserted.rowcount == 1 else None


def valid_login(path: Path, key: bytes, email: str, password: str) -> bool:
    with closing(sqlite3.connect(path)) as db:
        row = db.execute(
            "SELECT lozinka_hash FROM studenti WHERE unipu_email = ?", (email,)
        ).fetchone()
    return row is not None and hmac.compare_digest(row[0], password_hash(key, email, password))
