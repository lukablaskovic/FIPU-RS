import asyncio
import random
from contextlib import contextmanager
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query, Request, status
from fastapi.security import HTTPBearer

from models.GreskaResponse import GreskaResponse
from models.KameraResponse import KameraResponse
from models.OcitanjeResponse import OcitanjeResponse

router = APIRouter(
    prefix="/kamere", dependencies=[Depends(HTTPBearer(auto_error=False))],
    responses={
        status.HTTP_401_UNAUTHORIZED: {
            "model": GreskaResponse,
            "description": "Potreban je valjan studentski token.",
            "headers": {"WWW-Authenticate": {"schema": {"type": "string", "enum": ["Bearer"]}}},
        },
    },
)

MAX_STUDENATA = 5
aktivna_ocitanja: dict[str, int] = {}
MAX_ISTODOBNIH_OCITANJA = 120

mjesta_za_ocitanja = asyncio.BoundedSemaphore(MAX_ISTODOBNIH_OCITANJA)

KAMERE = {
    "PU-01": ("Pula", "sjever"),
    "PU-02": ("Pula", "jug"),
    "RO-01": ("Rovinj", "sjever"),
    "RO-02": ("Rovinj", "jug"),
    "PO-01": ("Poreč", "sjever"),
    "PO-02": ("Poreč", "jug"),
}


@contextmanager
def mjesto_za_studenta(email: str):
    if email not in aktivna_ocitanja and len(aktivna_ocitanja) >= MAX_STUDENATA:
        raise HTTPException(
            status.HTTP_429_TOO_MANY_REQUESTS,
            f"Dosegnut je najveći broj studenata koji istodobno dohvaćaju očitanja ({MAX_STUDENATA}).",
            headers={"Retry-After": "15"},
        )
    aktivna_ocitanja[email] = aktivna_ocitanja.get(email, 0) + 1
    try:
        yield
    finally:
        aktivna_ocitanja[email] -= 1
        if aktivna_ocitanja[email] == 0:
            del aktivna_ocitanja[email]


@router.get("", summary="Vraća popis svih kamera", response_model=list[KameraResponse])
async def popis_kamera():
    return [
        {"kamera_id": ident, "grad": grad, "ulaz": ulaz}
        for ident, (grad, ulaz) in KAMERE.items()
    ]


# Primjer dohvata popisa kamera (umetnite access_token iz odgovora na prijavu):
# curl http://127.0.0.1:8000/kamere \
#   -H 'Authorization: Bearer <access_token>'


@router.get(
    "/{kamera_id}/ocitanje", summary="Vraća očitanje za odabranu kameru kamera_id",
    response_model=OcitanjeResponse,
    responses={
        status.HTTP_404_NOT_FOUND: {"model": GreskaResponse, "description": "Kamera ne postoji."},
        status.HTTP_429_TOO_MANY_REQUESTS: {
            "model": GreskaResponse,
            "description": "Dosegnuto je ograničenje broja aktivnih studenata ili očitanja.",
            "headers": {
                "Retry-After": {
                    "description": "Sekunde do ponovnog pokušaja: 15 za ograničenje studenata, 30 za ograničenje očitanja.",
                    "schema": {"type": "integer", "enum": [15, 30]},
                }
            },
        },
        status.HTTP_503_SERVICE_UNAVAILABLE: {"model": GreskaResponse, "description": "Kamera je privremeno nedostupna."},
    },
)
async def ocitanje(
    kamera_id: str,
    request: Request,
    interval: Literal["jutro", "noć"] = "jutro",
    scenarij: Literal["normalno", "poteskoce"] = "normalno",
    pokusaj: int = Query(1, ge=1),
):
    # nepostojeća kamera
    if kamera_id not in KAMERE:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Kamera ne postoji.")

    # previše istodobnih očitanja
    if mjesta_za_ocitanja.locked():
        raise HTTPException(
            status.HTTP_429_TOO_MANY_REQUESTS,
            "Previše istodobnih očitanja.",
            headers={"Retry-After": "30"},
        )
    async with mjesta_za_ocitanja:
        with mjesto_za_studenta(request.state.unipu_email):
            if scenarij == "poteskoce" and kamera_id == "PU-02" and pokusaj == 1:
                raise HTTPException(
                    status.HTTP_503_SERVICE_UNAVAILABLE,
                    "Kamera je privremeno nedostupna.",
                )
            slow = scenarij == "poteskoce" and kamera_id == "RO-02"
            await asyncio.sleep(3 if slow else 0.3)
            grad, ulaz = KAMERE[kamera_id]
            return {
                "kamera_id": kamera_id,
                "grad": grad,
                "ulaz": ulaz,
                "interval": interval,
                "broj_vozila": random.randint(0, 20 if interval == "noć" else 100),
            }


# Primjer dohvata jutarnjeg očitanja kamere PU-01:
# curl 'http://127.0.0.1:8000/kamere/PU-01/ocitanje?interval=jutro' \
#   -H 'Authorization: Bearer <access_token>'
