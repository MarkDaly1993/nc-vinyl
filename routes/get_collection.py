import json
import os

from dotenv import load_dotenv
from fastapi import APIRouter, HTTPException
import urllib.request as request

from psycopg.rows import dict_row
import urllib

from custom_types.record_collection import UserCollection, Vinyl

from db.connection import get_connection

from routes.get_user import router as collection_router



load_dotenv(".env.development")

key = os.getenv("DISCOGSKEY")
secret = os.getenv("DISCOGSSECRET")


def get_from_discogs(release_id: int) -> Vinyl:
    try:
        url = f"https://api.discogs.com/releases/{release_id}"
        req = request.Request(
            url,
            headers={
                "User-Agent": "exiiraVinyl/0.1",
                "Authorization": f"Discogs key={key}, secret={secret}",
            },
        )

        with request.urlopen(req, timeout=10) as res:
            if res.status == 200:
                data = json.load(res)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            raise HTTPException(
                status_code=404, detail=f"Release {release_id} not found"
            )
        raise HTTPException(status_code=502, detail=f"Discogs error {e.code}")
    except urllib.error.URLError as e:
        raise HTTPException(
            status_code=502, detail=f"Couldn't reach Discogs: {e.reason}"
        )

    vinyl = Vinyl.from_discogs(data)
    print(vinyl)
    return vinyl


@collection_router.get("/{id}/collection")
def get_collection(id: int) -> UserCollection:
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as crsr:
            crsr.execute(
                """SELECT * FROM users_record_collections
            WHERE user_id = %s""",
                (id,),
            )
            collection = crsr.fetchall()
            conn.commit()
        vinyls = [get_from_discogs(row["record_id"]) for row in collection]

    return {"collection": [v.model_dump(mode="json") for v in vinyls]}
