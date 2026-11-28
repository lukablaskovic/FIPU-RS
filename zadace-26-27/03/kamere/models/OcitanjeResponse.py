from typing import Literal

from pydantic import Field

from models.KameraResponse import KameraResponse


class OcitanjeResponse(KameraResponse):
    interval: Literal["jutro", "noć"]
    broj_vozila: int = Field(ge=0, le=100)
