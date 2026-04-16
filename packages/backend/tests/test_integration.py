"""Integration tests: POST each example's code to /execute and verify valid traces."""

import pytest
from httpx import AsyncClient


@pytest.mark.anyio
async def test_all_examples_execute_successfully(client: AsyncClient):
    """Every example must produce a valid trace with no errors."""
    examples_res = await client.get("/examples")
    examples = examples_res.json()

    for ex in examples:
        # Fetch the example code
        detail_res = await client.get(f"/examples/{ex['slug']}")
        detail = detail_res.json()

        # Execute it
        exec_res = await client.post("/execute", json={"code": detail["code"]})
        assert exec_res.status_code == 200, (
            f"Example '{ex['slug']}' returned HTTP {exec_res.status_code}"
        )

        trace = exec_res.json()["trace"]
        assert trace["error"] is None, (
            f"Example '{ex['slug']}' produced error: {trace['error']}"
        )
        assert trace["total_steps"] > 0, (
            f"Example '{ex['slug']}' produced 0 steps"
        )

        # Verify steps have valid structure
        for step in trace["steps"]:
            assert "step_id" in step
            assert "line_number" in step
            assert "event_type" in step
            assert step["line_number"] > 0


@pytest.mark.anyio
async def test_examples_have_tensor_states(client: AsyncClient):
    """Examples that use torch operations should have tensor states in their traces."""
    examples_res = await client.get("/examples")
    examples = examples_res.json()

    for ex in examples:
        detail_res = await client.get(f"/examples/{ex['slug']}")
        detail = detail_res.json()

        exec_res = await client.post("/execute", json={"code": detail["code"]})
        trace = exec_res.json()["trace"]

        # At least one step should have tensor states
        has_tensors = any(len(s["tensor_states"]) > 0 for s in trace["steps"])
        assert has_tensors, (
            f"Example '{ex['slug']}' has no steps with tensor states"
        )
