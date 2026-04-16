"""GET /tutorials — Guided tutorials with step-synced annotations."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.data.tutorials import LEGACY_TUTORIAL_SLUGS, TUTORIALS

router = APIRouter()


@router.get("")
async def list_tutorials():
    """List all available tutorials (without full code/annotations)."""
    return [
        {
            "slug": slug,
            "title": t["title"],
            "description": t["description"],
            "category": t["category"],
            "estimated_minutes": t["estimated_minutes"],
            "prerequisites": t["prerequisites"],
        }
        for slug, t in TUTORIALS.items()
        if slug not in LEGACY_TUTORIAL_SLUGS
    ]


@router.get("/{slug}")
async def get_tutorial(slug: str):
    """Get a tutorial's full data including code and annotations."""
    if slug not in TUTORIALS:
        raise HTTPException(status_code=404, detail=f"Tutorial '{slug}' not found")
    return {**TUTORIALS[slug], "slug": slug}
