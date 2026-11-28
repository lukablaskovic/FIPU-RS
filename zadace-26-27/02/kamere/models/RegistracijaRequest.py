from pydantic import BaseModel, Field, field_validator

EMAIL_ATOM = r"[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]+"


class RegistracijaRequest(BaseModel):
    unipu_email: str = Field(
        pattern=rf"^{EMAIL_ATOM}(\.{EMAIL_ATOM})*@unipu\.hr$",
        max_length=73,
        examples=["ana.horvat@unipu.hr"],
    )

    @field_validator("unipu_email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        return value.lower()
