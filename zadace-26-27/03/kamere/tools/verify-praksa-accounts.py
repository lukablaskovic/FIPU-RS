"""Compare local RS3 registrations with the VM without displaying account data."""

import hashlib
import hmac
import json
import secrets
import shlex
import sqlite3
import subprocess
import sys
from pathlib import Path


def snapshot(directory, challenge):
    key = (directory / "jwt.key").read_bytes()

    def digest(value):
        return hmac.digest(challenge, value, hashlib.sha256).hex()

    with sqlite3.connect((directory / "studenti.sqlite3").as_uri() + "?mode=ro", uri=True) as db:
        accounts = [
            digest(email.encode() + b"\0" + verifier)
            for email, verifier in db.execute("SELECT unipu_email, lozinka_hash FROM studenti")
        ]
    return digest(key), accounts


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--vm":
        print(json.dumps(snapshot(Path("/home/lblaskovic/rs/rs3/kamere-data"), bytes.fromhex(sys.argv[2]))))
    else:
        challenge = secrets.token_bytes(32)
        source = Path(__file__).resolve()
        local_key, accounts = snapshot(source.parents[1] / ".local", challenge)
        result = subprocess.run(
            ["ssh", "praksa", shlex.join(["python3", "-", "--vm", challenge.hex()])],
            input=source.read_bytes(), stdout=subprocess.PIPE, check=True,
        )
        vm_key, deployed = json.loads(result.stdout)
        matched = len(set(accounts).intersection(deployed))
        print(f"Matching original accounts: {matched}/{len(accounts)}")
        print(f"Matching signing key: {local_key == vm_key}")
        sys.exit(0 if matched == len(accounts) and local_key == vm_key else 1)
