from fastapi import APIRouter, HTTPException, Depends
from db.connection import get_connection
import psycopg
import requests
from dotenv import load_dotenv
import os
import re

barcode_router = APIRouter(prefix="/api/barcode")

load_dotenv(".env.development")


def split_title(full_title: str):
    parts = re.split(r"\s+[-–—]\s+", full_title, maxsplit=1)
    if len(parts) == 2:
        return parts[0].strip(), parts[1].strip()  # artist, album
    return "", full_title.strip()


@barcode_router.get("/{barcode}", status_code=200)
def get_record_by_barcode(barcode: int):

    if len(str(barcode)) <= 7:
        raise HTTPException(
            status_code=400, detail=f"barcode must be at least 7 digits long"
        )
    try:
        url = f"https://api.discogs.com/database/search?barcode={barcode}"
        header = {
            "User-Agent": os.getenv("DISCOGSUSERAGENT"),
            "Authorization": f"Discogs key={os.getenv("DISCOGSKEY")}, secret={os.getenv("DISCOGSSECRET")}",
        }
        response = requests.get(url, headers=header, timeout=10)
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Couldn't reach Discogs: {e}")
    data = response.json()
    if len(data["results"]) == 0:
        raise HTTPException(
            status_code=404, detail=f"no records with that barcode found"
        )
    records = data["results"]
    record_list = []
    print(records)
    for record in records:
        title_artist = split_title(record["title"])
        record_list.append(
            {
                "id": record["id"],
                "artist": title_artist[0].strip(),
                "title": title_artist[1].strip(),
                "genre": record["genre"],
                "format": record["format"],
                "year": record["year"],
                "cover_image": record["cover_image"],
                "thumbnail": record["thumb"],
            }
        )
    return {"records": record_list}
