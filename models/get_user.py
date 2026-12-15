from fastapi import HTTPException
from psycopg.rows import dict_row
from db.connection import get_connection
from custom_types.user import User


def get_user_by_id(user_id: int):
    """Return the user with this id, or raise a 404 if none exists."""
    conn = get_connection()
    with conn.cursor(row_factory=dict_row) as curs:
        curs.execute(
            "SELECT user_id, username, email, username FROM users WHERE user_id = %s;",
            (user_id,),
        )
        user = curs.fetchone()
    conn.close()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail={"code": "Not Found", "message": "User not found"},
        )
    return User(**user)