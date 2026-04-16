"""Sandboxed execution service — runs user code through the trace engine."""

from __future__ import annotations

import json
import re
from dataclasses import asdict

from pytorch_tutor import Tracer


# Disallowed imports/operations for basic sandboxing.
# Each entry is a regex; word-boundary patterns avoid false positives on method calls
# (e.g., `model.eval()` must not match the builtin `eval(...)`).
FORBIDDEN_PATTERNS: list[tuple[str, str]] = [
    (r"\bos\.system\b", "os.system"),
    (r"\bsubprocess\b", "subprocess"),
    (r"\bshutil\.rmtree\b", "shutil.rmtree"),
    (r"(?<![\w.])open\s*\(", "open("),
    (r"__import__\s*\(\s*['\"]os['\"]", "__import__('os')"),
    (r"(?<![\w.])eval\s*\(", "eval("),
    (r"(?<![\w.])exec\s*\(", "exec("),
]


def _basic_sandbox_check(code: str) -> str | None:
    """Basic static analysis to catch obviously dangerous code.

    Returns an error message if the code is rejected, None if OK.
    This is NOT a security boundary — production should use Docker containers.
    """
    for pattern, label in FORBIDDEN_PATTERNS:
        if re.search(pattern, code):
            return f"Forbidden pattern detected: '{label}'. For security, file I/O and system calls are not allowed."
    return None


def run_trace(code: str, max_steps: int = 500) -> dict:
    """Execute PyTorch code and return the trace as a dict.

    Args:
        code: Python source code with PyTorch operations.
        max_steps: Maximum number of trace steps before stopping.

    Returns:
        A dict representation of the ExecutionTrace.
    """
    # Basic safety check
    rejection = _basic_sandbox_check(code)
    if rejection:
        return {
            "code": code,
            "total_steps": 0,
            "steps": [],
            "error": rejection,
            "stdout": "",
        }

    tracer = Tracer(max_steps=max_steps)
    trace = tracer.execute(code)
    return json.loads(trace.to_json())
