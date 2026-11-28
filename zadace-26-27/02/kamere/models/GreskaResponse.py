from pydantic import BaseModel


class GreskaResponse(BaseModel):
    detail: str
