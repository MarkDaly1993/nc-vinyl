from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from db.connection import get_connection
from custom_types.record_collection import Vinyl
from psycopg.rows import dict_row
from routes.get_collection import get_from_discogs

post_collection_router = APIRouter()

class CreateCollection(BaseModel):
    record_id: int

class CollectionEntry(BaseModel):
    entry_id: int
    user_id: int
    date_added: str
    record: Vinyl

@post_collection_router.post("/{user_id}/collection", status_code=201)
def post_collection(user_id: int, body: CreateCollection) -> CollectionEntry:

    try:
        user_id = int(user_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="User ID is not valid")

    if user_id <= 0:
        raise HTTPException(status_code=400, detail="User ID is not valid")

    vinyl = get_from_discogs(body.record_id)

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as crsr:
            crsr.execute("""SELECT id FROM users WHERE id = %s""", (user_id,))
            if crsr.fetchone() is None:
                raise HTTPException(status_code=404, detail="User not found")

            crsr.execute(
                """INSERT INTO users_record_collections (user_id, record_id)
                VALUES (%s, %s)
                RETURNING entry_id, user_id, date_added;""",
                (user_id, vinyl.record_id),
            )
            row = crsr.fetchone()

    return CollectionEntry(
        entry_id=row["entry_id"],
        user_id=row["user_id"],
        date_added=row["date_added"].isoformat(),
        record=vinyl,
    )