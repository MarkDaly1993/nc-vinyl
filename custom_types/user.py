from pydantic import EmailStr, BaseModel

class User(BaseModel):
    sub: str
    email: EmailStr | None = None
    username: str | None = None