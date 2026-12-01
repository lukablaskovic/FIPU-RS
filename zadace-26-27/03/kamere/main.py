import os
from contextlib import asynccontextmanager

from fastapi import FastAPI

from middleware.authorize import authorize
from jwt_key import data_directory, load_signing_key
from models.HealthResponse import HealthResponse
from routers import auth, kamere
from studenti import initialize_students


@asynccontextmanager
async def lifespan(app):
    app.state.jwt_key = load_signing_key()
    app.state.students_db = data_directory() / "studenti.sqlite3"
    initialize_students(app.state.students_db)
    yield


app = FastAPI(
    title="RS – poslužitelj za simuliranje prometnih kamera (Vježba 3)",
    description="26.11.2026.",
    root_path=os.environ.get("RS3_ROOT_PATH", ""),
    lifespan=lifespan,
    redoc_url=None,
)

app.middleware("http")(authorize)
app.include_router(auth.router)
app.include_router(kamere.router)


@app.get("/health", response_model=HealthResponse)
async def health():
    return {"status": "ok, živ sam i zdrav!"}


# Primjer provjere dostupnosti poslužitelja:
# curl http://127.0.0.1:8000/health
