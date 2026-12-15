from fastapi import Depends, HTTPException
from datetime import datetime, timezone, timedelta
from utils.config import get_secret, ALGORITHM
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from models.get_user import get_user_by_id
import jwt
from custom_types.user import TokenUser 


def create_access_token(id: int) -> str:
    payload = {
        "sub": str(id),
        "exp": datetime.now(timezone.utc)+timedelta(hours=1)
    }

    return jwt.encode(payload, get_secret(), algorithm=ALGORITHM)

bearer_scheme = HTTPBearer(auto_error=False)

def get_current_user(credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme)):

    unauthorised = HTTPException(
    status_code=401,
    detail={"code": "Unauthorized", "message": "Missing or invalid token"},
    headers={"WWW-Authenticate": "Bearer"},
)

    if credentials is None:
        raise unauthorised

    try:
        payload = jwt.decode(credentials.credentials, get_secret(), [ALGORITHM])
        user_id = int(payload["sub"])
    except (jwt.PyJWTError, KeyError, ValueError):
        raise unauthorised

    get_user_by_id(user_id)

    return TokenUser(**payload)