import json
import os

from dotenv import load_dotenv
from fastapi import APIRouter, Depends, HTTPException

from psycopg.rows import dict_row

import requests

from custom_types.record_collection import UserCollection, Vinyl

from db.connection import get_connection

from routes.get_user import router as collection_router
from utils.auth import get_optional_user_id

load_dotenv(".env.development")

key = os.getenv("DISCOGSKEY")
secret = os.getenv("DISCOGSSECRET")
useragent = os.getenv("DISCOGSUSERAGENT")

def fetch_discogs_release(release_id: int) -> dict:
    """Fetches raw Discogs /releases/{id} JSON"""
    url = f"https://api.discogs.com/releases/{release_id}"
    headers = {
        "User-Agent": useragent,
        "Authorization": f"Discogs key={key}, secret={secret}",
    }

    try:
        res = requests.get(url, headers=headers, timeout=10)
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Couldn't reach Discogs: {e}")

    if res.status_code == 404:
        raise HTTPException(status_code=404, detail=f"Release {release_id} not found")
    if not res.ok:
        raise HTTPException(status_code=502, detail=f"Discogs error {res.status_code}")

    return res.json()

def get_from_discogs(release_id: int) -> Vinyl:
    """
    gets the Vinyl info for a certain vinyl with release_id as paramater

    @PARAMS: release_id: int
    @PERMISSION: public
    """
    return Vinyl.from_discogs(fetch_discogs_release(release_id))


@collection_router.get("/{id}/collection")
def get_collection(id: str, user_auth_id=Depends(get_optional_user_id)) -> UserCollection:
    if not id.isdigit():
        raise HTTPException(status_code=400, detail="User id must be a number")
    user_id = int(id)
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as crsr:
            crsr.execute("SELECT * FROM users WHERE id = %s", (id,))
            result = crsr.fetchone()
            if result is None:
                raise HTTPException(status_code=404, detail="User not found")
            if result['is_public'] == False and result['id'] != user_auth_id:
                raise HTTPException(status_code=401, detail="Unauthorised: Private user profile")
            crsr.execute(
                """SELECT * FROM users_record_collections
            WHERE user_id = %s""",
                (user_id,),
            )
            collection = crsr.fetchall()
            conn.commit()
        vinyls = [get_from_discogs(row["record_id"]) for row in collection]

    return {"collection": [v.model_dump(mode="json") for v in vinyls]}
