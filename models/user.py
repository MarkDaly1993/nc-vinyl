from fastapi import HTTPException
from psycopg.rows import dict_row
from db.connection import get_connection


def get_user_by_id(user_id: int):
    """Return the user with this id, or raise a 404 if none exists."""
    conn = get_connection()
    with conn.cursor(row_factory=dict_row) as curs:
        curs.execute(
            "SELECT id AS user_id, username FROM users WHERE id = %s;",
            (user_id,),
        )
        user = curs.fetchone()
    conn.close()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail={"code": "Not Found", "message": "User not found"},
        )
    return user

def get_user_email(user_id: int):
    conn = get_connection()
    with conn.cursor() as curs:
        curs.execute("SELECT email FROM users WHERE id = %s;", (user_id,))
        row = curs.fetchone()
    conn.close()
    return row[0] if row else None

def get_user_privacy_status(user_id: int):
    conn = get_connection()
    with conn.cursor() as curs:
        curs.execute("SELECT is_public FROM users WHERE id = %s;", (user_id,))
        row = curs.fetchone()
    conn.close()
    return row[0] if row else None