from pydantic import BaseModel, Field


class CreateUserSchema(BaseModel):
    username: str = Field(min_length=2, max_length=255)
    password: str = Field(min_length=6, max_length=255)

    class Config:
        from_attributes = True


class UserSaveSchema(BaseModel):
    username: str

    class Config:
        from_attributes = True


class UserSchema(CreateUserSchema):
    class Config:
        from_attributes = True
