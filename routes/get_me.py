from fastapi import APIRouter, HTTPException, Depends
from utils.auth import get_current_user
from custom_types.user import TokenUser


auth_user_router = APIRouter()

@auth_user_router.get("/me", status_code=200)
def get_me(user: TokenUser = Depends(get_current_user)):
    return user