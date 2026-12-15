from fastapi import APIRouter, HTTPException, Depends
from db.connection import get_connection
from utils.auth import get_current_valid_user_id

auth_user_router = APIRouter()

@auth_user_router.get("/me", status_code=200)
def get_me(user_id: int = Depends(get_current_valid_user_id)):
    return {"user": user_id}