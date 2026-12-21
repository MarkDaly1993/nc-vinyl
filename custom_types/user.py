from pydantic import EmailStr, BaseModel

class User(BaseModel):
    user_id: int
    username: str | None = None
    email: EmailStr | None = None
    is_public: bool | None = None