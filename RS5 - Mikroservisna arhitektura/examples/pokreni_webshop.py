import argparse
import errno
import os
import signal
import socket
import subprocess
import sys
import time
from contextlib import suppress


def provjeri_port(port):
    adresa = ("127.0.0.1", port)
    with socket.socket() as veza:
        # Na macOS-u SO_REUSEADDR može dopustiti bind uz postojeći wildcard listener.
        veza.settimeout(0.2)
        if veza.connect_ex(adresa) == 0:
            sys.exit(f"Port {port} je već zauzet.")

    with socket.socket() as test:
        test.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            test.bind(adresa)
            test.listen()
        except OSError as greska:
            if greska.errno == errno.EADDRINUSE:
                sys.exit(f"Port {port} je već zauzet.")
            raise


def pokreni(argumenti, priprema=None):
    # Makefile šalje jedan par (portovi, naredba) za svaki proces.
    if not argumenti or len(argumenti) % 2:
        sys.exit("Očekuju se parovi (portovi, naredba).")
    poslovi = list(zip(argumenti[::2], argumenti[1::2]))
    for portovi, _ in poslovi:
        for port in portovi.split(","):
            provjeri_port(int(port))

    if priprema:
        status = subprocess.call(priprema, shell=True)
        if status:
            return status

    prekid = None

    def zatrazi_prekid(signum, _):
        nonlocal prekid
        prekid = 128 + signum

    signal.signal(signal.SIGINT, zatrazi_prekid)
    signal.signal(signal.SIGTERM, zatrazi_prekid)

    procesi = []
    try:
        for _, naredba in poslovi:
            if prekid is not None:
                break
            procesi.append(subprocess.Popen(naredba, shell=True, start_new_session=True))

        while prekid is None:
            for proces in procesi:
                status = proces.poll()
                if status is not None:
                    return status if status >= 0 else 128 - status
            time.sleep(0.1)

        return prekid
    finally:
        # Zaustavi i podprocese koje su pokrenuli npm i NGINX.
        for proces in procesi:
            with suppress(ProcessLookupError):
                os.killpg(proces.pid, signal.SIGTERM)
        for proces in procesi:
            try:
                proces.wait(timeout=5)
            except subprocess.TimeoutExpired:
                with suppress(ProcessLookupError):
                    os.killpg(proces.pid, signal.SIGKILL)
                proces.wait()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--priprema")
    parser.add_argument("poslovi", nargs="+")
    argumenti = parser.parse_args()
    sys.exit(pokreni(argumenti.poslovi, argumenti.priprema))
