from datetime import datetime, timedelta, timezone

import jwt
from fastapi import APIRouter, HTTPException, Request, status

from middleware.authorize import AUDIENCE, ISSUER
from models.GreskaResponse import GreskaResponse
from models.PrijavaResponse import PrijavaResponse
from models.RegistracijaResponse import RegistracijaResponse
from models.PrijavaRequest import PrijavaRequest
from models.RegistracijaRequest import RegistracijaRequest
from studenti import register_student, valid_login

TOKEN_TTL = timedelta(hours=1)
router = APIRouter(prefix="/auth")


@router.post(
    "/register",
    summary="Registracija studenta i izdavanje privremene lozinke",
    response_model=RegistracijaResponse,
    responses={
        status.HTTP_409_CONFLICT: {
            "model": GreskaResponse,
            "description": "Adresa je već registrirana.",
        }
    },
)
def register(registracija: RegistracijaRequest, request: Request):
    state = request.app.state
    email = registracija.unipu_email
    request.state.unipu_email = email
    password = register_student(state.students_db, state.jwt_key, email)
    if password is None:
        raise HTTPException(status.HTTP_409_CONFLICT, "Ova adresa je već registrirana.")
    return {"unipu_email": email, "lozinka": password}


# Primjer registracije (unesite svoju adresu):
# curl -X POST http://127.0.0.1:8000/auth/register \
#   -H 'Content-Type: application/json' \
#   -d '{"unipu_email":"ana.horvat@unipu.hr"}'


@router.post(
    "/login",
    summary="Prijava i izdavanje pristupnog JWT tokena",
    response_model=PrijavaResponse,
    responses={
        status.HTTP_401_UNAUTHORIZED: {
            "model": GreskaResponse,
            "description": "Neispravna adresa ili lozinka.",
        }
    },
)
def login(prijava: PrijavaRequest, request: Request):
    state = request.app.state
    if not valid_login(
        state.students_db,
        state.jwt_key,
        prijava.unipu_email,
        prijava.lozinka.get_secret_value(),
    ):
        raise HTTPException(
            status.HTTP_401_UNAUTHORIZED, "Neispravna adresa ili lozinka."
        )
    request.state.unipu_email = prijava.unipu_email
    now = datetime.now(timezone.utc)
    claims = {
        "sub": prijava.unipu_email,
        "iss": ISSUER,
        "aud": AUDIENCE,
        "iat": now,
        "exp": now + TOKEN_TTL,
    }
    token = jwt.encode(claims, request.app.state.jwt_key, algorithm="HS256")
    return {
        "access_token": token,
        "token_type": "bearer",
        "expires_in": int(TOKEN_TTL.total_seconds()),
    }


# Primjer prijave (unesite lozinku dobivenu pri registraciji):
# curl -X POST http://127.0.0.1:8000/auth/login \
#   -H 'Content-Type: application/json' \
#   -d '{"unipu_email":"ana.horvat@unipu.hr","lozinka":"ABC234"}'
