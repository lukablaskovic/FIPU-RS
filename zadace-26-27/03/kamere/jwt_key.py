import os
import secrets
from pathlib import Path
from tempfile import NamedTemporaryFile


def data_directory() -> Path:
    return Path(os.environ.get("KAMERE_DATA_DIR", Path(__file__).parent / ".local"))


def load_signing_key() -> bytes:
    directory = data_directory()
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    path = directory / "jwt.key"
    if not path.exists():
        # Objavi dovršeni ključ samo ako ga drugi proces nije već izradio.
        with NamedTemporaryFile(dir=directory) as tmp:
            tmp.write(secrets.token_bytes(32))
            tmp.flush()
            try:
                os.link(tmp.name, path)
            except FileExistsError:
                pass
    return path.read_bytes()
