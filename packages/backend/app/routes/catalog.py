"""GET /catalog — Full learning catalog with tracks and tutorial metadata."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.data.catalog import TRACKS

router = APIRouter()


@router.get("")
async def list_tracks():
    """Return all tracks with their tutorial metadata."""
    return TRACKS


@router.get("/tracks/{track_id}")
async def get_track(track_id: str):
    """Return a single track by its ID."""
    for track in TRACKS:
        if track["id"] == track_id:
            return track
    raise HTTPException(status_code=404, detail=f"Track '{track_id}' not found")


@router.get("/stats")
async def catalog_stats():
    """Return summary statistics for the catalog."""
    total = sum(len(t["tutorials"]) for t in TRACKS)
    implemented = sum(
        1
        for t in TRACKS
        for tut in t["tutorials"]
        if tut["status"] == "implemented"
    )
    return {
        "total_tracks": len(TRACKS),
        "total_tutorials": total,
        "implemented": implemented,
        "planned": total - implemented,
    }
