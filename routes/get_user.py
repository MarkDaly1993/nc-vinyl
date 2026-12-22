from fastapi import APIRouter, HTTPException, Depends
from db.connection import get_connection


router = APIRouter(prefix="/users", tags=["users"])

@router.get("")
def get_users():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """SELECT * FROM users ORDER BY id ASC;"""
    )

    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return {"users": rows}

@router.get("/{user_id}")
def get_user_id(user_id: str):

    try:
        user_id = int(user_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="User ID is not valid")

    if user_id < 1:
        raise HTTPException(status_code=400, detail="User ID is not valid")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """SELECT id, name, username, favourites, wishlist, address, long, lat
        FROM users
        WHERE id = %s;""",
        (user_id, )
    )

    row = cursor.fetchone()
    
    if row == None:
        raise HTTPException(status_code=404, detail="User not found")

    cursor.close()
    conn.close()

    return {
        "user": 
        {"user_id": row[0],
        "name": row[1],
        "username": row[2],
        "favourites": row[3],
        "wishlist": row[4],
        "address": row[5],
        "long": row[6],
        "lat": row[7]}
        }