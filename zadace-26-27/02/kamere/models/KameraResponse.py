from pydantic import BaseModel


class KameraResponse(BaseModel):
    kamera_id: str
    grad: str
    ulaz: str
