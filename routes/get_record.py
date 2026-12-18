from fastapi import APIRouter, HTTPException
from custom_types.record_collection import VinylDetails
from routes.get_collection import fetch_discogs_release

record_router = APIRouter(prefix="/records")

@record_router.get("/{record_id}", status_code=200)
def get_record(record_id: str) -> dict:

    if not record_id.isdigit():
        raise HTTPException(status_code=400, detail="Record ID must be a number")

    vinyl = VinylDetails.from_discogs(fetch_discogs_release(int(record_id)))

    return {"record": vinyl.model_dump(mode="json")}