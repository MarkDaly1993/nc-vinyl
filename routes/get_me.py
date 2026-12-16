from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from utils.auth import get_current_user
from models.user import get_user_email
from custom_types.user import User


auth_user_router = APIRouter()

class MeResponse(BaseModel):
    user: User

@auth_user_router.get("/me", response_model=MeResponse)
def get_me(user=Depends(get_current_user)):
    email = get_user_email(user["user_id"])
    return {"user": {**user, "email": email}}