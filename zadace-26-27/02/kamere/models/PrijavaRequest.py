from pydantic import Field, SecretStr

from models.RegistracijaRequest import RegistracijaRequest


class PrijavaRequest(RegistracijaRequest):
    lozinka: SecretStr = Field(max_length=128)
