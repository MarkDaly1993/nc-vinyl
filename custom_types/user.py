from pydantic import EmailStr, BaseModel

class TokenUser(BaseModel):
    sub: str
    email: EmailStr | None = None
    username: str | None = None