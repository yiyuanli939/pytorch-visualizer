"""JSON export utilities for execution traces."""

from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from pytorch_tutor.schema import ExecutionTrace


def to_json(trace: ExecutionTrace, pretty: bool = False) -> str:
    """Serialize an ExecutionTrace to JSON string."""
    indent = 2 if pretty else None
    return json.dumps(asdict(trace), default=str, indent=indent)


def to_file(trace: ExecutionTrace, path: str | Path, pretty: bool = True) -> None:
    """Write an ExecutionTrace to a JSON file."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(to_json(trace, pretty=pretty))


def from_file(path: str | Path) -> ExecutionTrace:
    """Load an ExecutionTrace from a JSON file."""
    data = Path(path).read_text()
    return ExecutionTrace.from_json(data)
