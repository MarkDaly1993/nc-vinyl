import bcrypt
import psycopg
from fastapi import APIRouter, HTTPException
from db.connection import get_connection
from pydantic import BaseModel
from utils.passwords import hash_password

register_router = APIRouter(prefix="/auth", tags=["auth"])

class RegisterRequest(BaseModel):
    name: str | None = None
    email: str | None = None
    username: str | None = None
    password: str | None = None
    address: str | None = None
    is_public: bool | None = None

@register_router.post("/register", status_code=201)
def auth_register(body: RegisterRequest):

    if not body.name or not body.email or not body.username or not body.password:
        raise HTTPException(
            status_code=400,
            detail="Email and password are required"
        )

    hashed = hash_password(body.password)

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
                """INSERT INTO users
                (name, email, password, username, address, is_public)
                VALUES
                (%s, %s, %s, %s, %s, %s)
                RETURNING id, name, email, username, address, is_public;""",
                (body.username, body.name, body.email, hashed, body.address, body.is_public),
            )
    except psycopg.errors.UniqueViolation:
        conn.rollback()
        raise HTTPException(status_code=409, detail="Email or username already registered")
    
    row = cursor.fetchone()
    conn.commit()
    cursor.close()
    conn.close()

    return {
        "user": {
            "id": row[0],
            "name": row[1],
            "email": row[2],
            "username": row[3],
            "address": row[4],
            "is_public": row[5]
        }
    }