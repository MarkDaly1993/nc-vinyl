from fastapi import APIRouter, HTTPException, Depends
from db.connection import get_connection
import psycopg
import requests
from dotenv import load_dotenv
import os
import json

barcode_router = APIRouter(prefix="/api/barrcode")

load_dotenv(".env.development")


@barcode_router.get("/{barrcode}", status_code= 200)
def get_record_by_barrcode(barrcode: int):

    if len(str(barrcode)) <= 7:
        raise HTTPException(status_code=400, detail=f"barrcode must be at least 7 digits long") 
    try:
        url = f"https://api.discogs.com/database/search?barcode={barrcode}"
        header = {"User-Agent": os.getenv("DISCOGSUSERAGENT"),
            "Authorization" : f"Discogs key={os.getenv("DISCOGSKEY")}, secret={os.getenv("DISCOGSSECRET")}"}
        response = requests.get(url, headers= header, timeout=10)
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Couldn't reach Discogs: {e}")
    if response.status_code == 404:
        raise HTTPException(status_code=404, detail=f"no records found for barrcode:{barrcode}")
    data = response.json()
    records = data["results"]
    record_list = []
    print(records)
    for record in records:
        title_artist= record['title'].split('-')
        record_list.append({'id': record["id"], 'title': title_artist[0].strip(),'artist': title_artist[1].strip(), 'genre':record["genre"], "format":record["format"], "year": record["year"], "cover_image": record["cover_image"], "thumbnail": record["thumb"]})
    return {"records": record_list}
    