from typing import Literal

from pydantic import BaseModel, Field


class PrijavaResponse(BaseModel):
    access_token: str
    token_type: Literal["bearer"]
    expires_in: int = Field(gt=0, examples=[3600])
