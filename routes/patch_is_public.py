from pydantic import BaseModel
from fastapi import APIRouter, HTTPException, Depends

from db.connection import get_connection
from utils.auth import get_current_user
from routes.get_me import auth_user_router as privacy_router

class UpdatePrivacy(BaseModel):
    is_public: bool

@privacy_router.patch("/me/privacy")
def patch_is_public(body: UpdatePrivacy, user: dict = Depends(get_current_user)):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE users
        SET is_public = %s
        WHERE id = %s
        RETURNING id, is_public;
        """,
        (body.is_public, user["user_id"])
        )

    row = cursor.fetchone()
    conn.commit()
    cursor.close()
    conn.close()

    return {"user_id": row[0], "is_public": row[1]}