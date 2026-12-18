from typing import Any

from pydantic import BaseModel, Field, HttpUrl

class Vinyl(BaseModel):
    artist: str
    title: str
    year: int | None = None
    country: str | None = None
    genres: list[str] = Field(default_factory=list)
    cover_url: str | None = None
    thumb_url: str | None = None
    record_id: int

    @classmethod
    def from_discogs(cls, data: dict[str, Any]) -> "Vinyl":
        """Build a Vinyl from a raw Discogs /releases/{id} response."""
        images = data.get("images") or []
        primary = next((i for i in images if i.get("type") == "primary"), None)

        return cls(
            artist=data.get("artists_sort") or ", ".join(a["name"] for a in data["artists"]),
            title=data["title"],
            year=data.get("year") or None,
            country=data.get("country"),
            genres=data.get("genres", []),
            cover_url=primary["uri"] if primary else None,
            thumb_url=data.get("thumb") or None,
            record_id=data.get("id"),
        )

class Track(BaseModel):
    position: str
    title: str
    duration: str | None = None

class VinylDetails(Vinyl):
    tracklist: list[Track] = Field(default_factory=list)

    @classmethod
    def from_discogs(cls, data: dict[str, Any]) -> "VinylDetails":
        base = Vinyl.from_discogs(data)
        tracks = [
            Track(position=t.get("position", ""), title=t["title"], duration=t.get("duration") or None)
            for t in data.get("tracklist", [])
            if t.get("type_") == "track"
        ]
        return cls(**base.model_dump(), tracklist=tracks)

class UserCollection(BaseModel):
    collection: list[Vinyl]