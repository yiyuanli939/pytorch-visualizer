"""Tests for /tutorials API endpoints."""

import pytest
from httpx import AsyncClient


@pytest.mark.anyio
async def test_list_tutorials(client: AsyncClient):
    res = await client.get("/tutorials")
    assert res.status_code == 200
    data = res.json()
    assert isinstance(data, list)
    assert len(data) >= 3
    listed_slugs = {tut["slug"] for tut in data}
    assert "intro-tensors" not in listed_slugs
    assert "understanding-autograd" not in listed_slugs
    assert "foundations-tensors" in listed_slugs
    assert "foundations-autograd" in listed_slugs
    for tut in data:
        assert "slug" in tut
        assert "title" in tut
        assert "description" in tut
        assert "category" in tut
        assert "estimated_minutes" in tut


@pytest.mark.anyio
async def test_get_tutorial_intro_tensors(client: AsyncClient):
    res = await client.get("/tutorials/intro-tensors")
    assert res.status_code == 200
    data = res.json()
    assert "code" in data
    assert "annotations" in data
    assert len(data["annotations"]) > 0
    # Each annotation should have step_range, title, explanation
    for ann in data["annotations"]:
        assert "step_range" in ann
        assert len(ann["step_range"]) == 2
        assert "title" in ann
        assert "explanation" in ann


@pytest.mark.anyio
async def test_get_tutorial_promoted_json_tutorial(client: AsyncClient):
    res = await client.get("/tutorials/tfm-multihead")
    assert res.status_code == 200
    data = res.json()

    assert data["source_details"]["label"] == "labml.ai"
    assert data["source_details"]["url"].endswith("labml_nn/transformers/mha.py")
    assert data["trace_validated"] is True
    assert len(data["annotations"]) >= 6
    assert data["key_concepts"]

    for ann in data["annotations"]:
        assert "step_range" in ann
        assert ann["step_range"][0] <= ann["step_range"][1]


@pytest.mark.anyio
async def test_get_tutorial_not_found(client: AsyncClient):
    res = await client.get("/tutorials/nonexistent")
    assert res.status_code == 404


@pytest.mark.anyio
async def test_tutorial_code_is_valid(client: AsyncClient):
    """Verify that each tutorial's code runs through /execute without errors."""
    tutorials_res = await client.get("/tutorials")
    tutorials = tutorials_res.json()

    for tut in tutorials:
        detail_res = await client.get(f"/tutorials/{tut['slug']}")
        detail = detail_res.json()

        exec_res = await client.post("/execute", json={"code": detail["code"]})
        exec_data = exec_res.json()

        assert exec_data["trace"]["error"] is None, (
            f"Tutorial '{tut['slug']}' code produced error: {exec_data['trace']['error']}"
        )
        assert exec_data["trace"]["total_steps"] > 0, (
            f"Tutorial '{tut['slug']}' produced 0 steps"
        )
