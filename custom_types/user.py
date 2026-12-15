from pydantic import EmailStr, BaseModel

class User(BaseModel):
    user_id: str
    username: str | None = None