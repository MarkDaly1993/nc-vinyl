
from fastapi import APIRouter, HTTPException
from db.connection import get_connection
from pydantic import BaseModel
from utils.passwords import verify_password
from utils.auth import create_access_token

login_router = APIRouter(prefix="/auth", tags=["auth"])

class LoginRequest(BaseModel):
    email: str | None = None
    password: str | None = None

@login_router.post("/login", status_code=200)
def auth_login(body: LoginRequest):

    if not body.email or not body.password:
        raise HTTPException(status_code=400, detail="Email and password required for log in")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
            "SELECT id, name, email, password FROM users WHERE email = %s;",
            (body.email,),
        )
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    
    if row is None or not verify_password(body.password, row[3]):
        raise HTTPException(status_code=401, detail="Email not found or password incorrect")

    return {"token": create_access_token(row[0])}