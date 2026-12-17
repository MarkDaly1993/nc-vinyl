from fastapi import APIRouter, HTTPException, Depends
from psycopg.errors import UniqueViolation
from pydantic import BaseModel
from db.connection import get_connection
from custom_types.record_collection import Vinyl
from psycopg.rows import dict_row
from routes.get_collection import get_from_discogs
from utils.auth import get_current_user

post_collection_router = APIRouter()

class CreateCollection(BaseModel):
    record_id: int

class CollectionEntry(BaseModel):
    entry_id: int
    user_id: int
    date_added: str
    record: Vinyl

@post_collection_router.post("/{user_id}/collection", status_code=201)
def post_collection(body: CreateCollection, user=Depends(get_current_user) ) -> CollectionEntry:

    user_id = user["user_id"]

    vinyl = get_from_discogs(body.record_id)
    if vinyl is None:
        raise HTTPException(status_code=404, detail="Record not found")

    conn = get_connection()
    try:
        with conn:
            with conn.cursor(row_factory=dict_row) as crsr:
                crsr.execute(
                    """INSERT INTO users_record_collections (user_id, record_id)
                    VALUES (%s, %s)
                    RETURNING entry_id, user_id, date_added;""",
                    (user_id, vinyl.record_id),
                )
                row = crsr.fetchone()
    except UniqueViolation:
        raise HTTPException(status_code=409, detail="Record already in collection")
    finally:
        conn.close()

    return CollectionEntry(
        entry_id=row["entry_id"],
        user_id=row["user_id"],
        date_added=row["date_added"].isoformat(),
        record=vinyl,
    )