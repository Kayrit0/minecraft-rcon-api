from pydantic import BaseModel, Field

from core.schemas.user import CreateUserSchema


class SignInDTO(CreateUserSchema):
    pass


class TokenPayload(BaseModel):
    username: str

    class Config:
        from_attributes = True
