from pydantic import BaseModel, EmailStr, Field, model_validator


class SignUpRequest(BaseModel):
    name: str
    email:EmailStr
    password: str = Field(min_length=8)
    password_confirm:str

    @model_validator(mode='after')
    def validate_password(self):
        if self.password != self.password_confirm:
            raise ValueError("Passwords don't match")
        return self


class SignInRequest(BaseModel):
    email: EmailStr
    password: str


class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"

class RefreshRequest(BaseModel):
    refresh_token: str


class UserCarsRequest(BaseModel):
    brand: str
    model: str
    color: str
    number: str