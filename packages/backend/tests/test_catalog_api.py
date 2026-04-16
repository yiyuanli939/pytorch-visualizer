"""Tests for /catalog API endpoints."""

import pytest
from httpx import AsyncClient


@pytest.mark.anyio
async def test_list_tracks(client: AsyncClient):
    res = await client.get("/catalog")
    assert res.status_code == 200
    tracks = res.json()
    assert isinstance(tracks, list)
    assert len(tracks) == 11  # 11 learning tracks


@pytest.mark.anyio
async def test_tracks_have_required_fields(client: AsyncClient):
    res = await client.get("/catalog")
    tracks = res.json()
    for track in tracks:
        assert "id" in track
        assert "title" in track
        assert "description" in track
        assert "order" in track
        assert "tutorials" in track
        assert isinstance(track["tutorials"], list)
        assert len(track["tutorials"]) > 0


@pytest.mark.anyio
async def test_tutorials_have_required_fields(client: AsyncClient):
    res = await client.get("/catalog")
    tracks = res.json()
    for track in tracks:
        for tut in track["tutorials"]:
            assert "slug" in tut
            assert "title" in tut
            assert "description" in tut
            assert "source" in tut
            assert "estimated_minutes" in tut
            assert "prerequisites" in tut
            assert "status" in tut
            assert tut["status"] in ("implemented", "planned")
            assert tut["source"] in ("labml.ai", "learnpytorch.io", "original")


@pytest.mark.anyio
async def test_total_tutorials_is_75(client: AsyncClient):
    res = await client.get("/catalog")
    tracks = res.json()
    total = sum(len(t["tutorials"]) for t in tracks)
    assert total == 80


@pytest.mark.anyio
async def test_get_track_by_id(client: AsyncClient):
    res = await client.get("/catalog/tracks/foundations")
    assert res.status_code == 200
    track = res.json()
    assert track["id"] == "foundations"
    assert len(track["tutorials"]) == 10


@pytest.mark.anyio
async def test_get_track_not_found(client: AsyncClient):
    res = await client.get("/catalog/tracks/nonexistent")
    assert res.status_code == 404


@pytest.mark.anyio
async def test_catalog_stats(client: AsyncClient):
    res = await client.get("/catalog/stats")
    assert res.status_code == 200
    stats = res.json()
    assert stats["total_tracks"] == 11
    assert stats["total_tutorials"] == 80
    assert stats["implemented"] == 80
    assert stats["implemented"] + stats["planned"] == stats["total_tutorials"]


@pytest.mark.anyio
async def test_implemented_tutorials_exist_in_tutorials_api(client: AsyncClient):
    """Every tutorial marked as 'implemented' should be accessible via /tutorials/{slug}."""
    catalog_res = await client.get("/catalog")
    tracks = catalog_res.json()

    for track in tracks:
        for tut in track["tutorials"]:
            if tut["status"] == "implemented":
                tut_res = await client.get(f"/tutorials/{tut['slug']}")
                assert tut_res.status_code == 200, (
                    f"Tutorial '{tut['slug']}' marked as implemented but not found at /tutorials/"
                )
