"""Tests for core API endpoints: /health, /examples, /execute."""

import pytest
from httpx import AsyncClient


@pytest.mark.anyio
async def test_health(client: AsyncClient):
    res = await client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


@pytest.mark.anyio
async def test_list_examples(client: AsyncClient):
    res = await client.get("/examples")
    assert res.status_code == 200
    data = res.json()
    assert isinstance(data, list)
    assert len(data) >= 14
    # Each example should have required fields
    for ex in data:
        assert "slug" in ex
        assert "title" in ex
        assert "description" in ex
        assert "category" in ex


@pytest.mark.anyio
async def test_get_example_tensor_basics(client: AsyncClient):
    res = await client.get("/examples/tensor-basics")
    assert res.status_code == 200
    data = res.json()
    assert "code" in data
    assert "import torch" in data["code"]


@pytest.mark.anyio
async def test_get_example_not_found(client: AsyncClient):
    res = await client.get("/examples/nonexistent-example")
    assert res.status_code == 404


@pytest.mark.anyio
async def test_execute_simple_code(client: AsyncClient):
    res = await client.post(
        "/execute",
        json={"code": "import torch\nx = torch.tensor([1.0, 2.0])"},
    )
    assert res.status_code == 200
    data = res.json()
    assert data["trace"]["total_steps"] > 0
    assert data["trace"]["error"] is None


@pytest.mark.anyio
async def test_execute_empty_code_rejected(client: AsyncClient):
    res = await client.post("/execute", json={"code": ""})
    assert res.status_code == 422


@pytest.mark.anyio
async def test_execute_forbidden_pattern(client: AsyncClient):
    res = await client.post("/execute", json={"code": "import os; os.system('ls')"})
    assert res.status_code == 200
    data = res.json()
    assert data["trace"]["error"] is not None
    assert "Forbidden" in data["trace"]["error"]


@pytest.mark.anyio
async def test_execute_syntax_error(client: AsyncClient):
    res = await client.post("/execute", json={"code": "def foo(:"})
    assert res.status_code == 200
    data = res.json()
    assert data["trace"]["error"] is not None
    assert "SyntaxError" in data["trace"]["error"]


@pytest.mark.anyio
async def test_execute_with_custom_max_steps(client: AsyncClient):
    res = await client.post(
        "/execute",
        json={
            "code": "import torch\nfor i in range(100): x = torch.tensor(float(i))",
            "max_steps": 10,
        },
    )
    assert res.status_code == 200
    data = res.json()
    assert len(data["trace"]["steps"]) <= 10
