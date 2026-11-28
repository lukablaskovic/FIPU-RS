from pydantic import BaseModel, Field


class RegistracijaResponse(BaseModel):
    unipu_email: str
    lozinka: str = Field(min_length=6, max_length=6)
