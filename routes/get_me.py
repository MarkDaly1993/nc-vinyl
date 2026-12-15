from fastapi import APIRouter, HTTPException, Depends
from utils.auth import get_current_user
from models.user import get_user_email


auth_user_router = APIRouter()

@auth_user_router.get("/me")
def get_me(user=Depends(get_current_user)):
    email = get_user_email(user["user_id"])
    return {"user": {**user, "email": email}}