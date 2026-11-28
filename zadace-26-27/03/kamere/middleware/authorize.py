import os
import sys
from urllib.parse import quote

import jwt
from fastapi import Request, status
from fastapi.responses import JSONResponse

ISSUER = "rs-kamere"
AUDIENCE = "kamere-api"
PUBLIC_PATHS = {"/auth/register", "/auth/login", "/health", "/docs", "/openapi.json"}


async def authorize(request: Request, call_next):
    if request.url.path not in PUBLIC_PATHS:
        scheme, _, token = request.headers.get("Authorization", "").partition(" ")
        try:
            if scheme.lower() != "bearer" or not token:
                raise jwt.InvalidTokenError()
            claims = jwt.decode(
                token,
                request.app.state.jwt_key,
                algorithms=["HS256"],
                issuer=ISSUER,
                audience=AUDIENCE,
                options={"require": ["sub", "exp", "iat", "iss"]},
            )
        except jwt.InvalidTokenError:
            return JSONResponse(
                {"detail": "Potreban je valjan studentski token."},
                status_code=status.HTTP_401_UNAUTHORIZED,
                headers={"WWW-Authenticate": "Bearer"},
            )

        request.state.unipu_email = claims["sub"]

    response = await call_next(request)
    email = getattr(request.state, "unipu_email", None)
    if email:
        if sys.stderr.isatty() and "NO_COLOR" not in os.environ:
            email = f"\033[32m{email}\033[0m"
        path = quote(request.url.path)
        print(f"{email}: {request.method} {path} {response.status_code}", file=sys.stderr)
    return response
