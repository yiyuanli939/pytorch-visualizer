"""POST /execute — Run user PyTorch code and return execution trace."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.executor import run_trace

router = APIRouter()


class ExecuteRequest(BaseModel):
    code: str = Field(..., min_length=1, max_length=10_000)
    max_steps: int = Field(default=500, ge=1, le=2000)


class ExecuteResponse(BaseModel):
    trace: dict
    error: str | None = None


@router.post("", response_model=ExecuteResponse)
async def execute_code(req: ExecuteRequest):
    """Execute PyTorch code and return the execution trace.

    The code is run through the trace engine which instruments it
    with checkpoints after each line, capturing tensor state,
    computational graph, and Python variable state at each step.
    """
    try:
        trace = run_trace(req.code, max_steps=req.max_steps)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Execution failed: {e}")

    return ExecuteResponse(
        trace=trace,
        error=trace.get("error"),
    )
