"""Parametrized tests: run every example code through the Tracer.

Validates that all example code snippets produce valid traces with
tensor states and no errors.
"""

import sys
import os
import pytest

# Add the backend to the path so we can import EXAMPLES
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "backend"))

from app.routes.examples import EXAMPLES
from pytorch_tutor import Tracer


EXAMPLE_SLUGS = list(EXAMPLES.keys())


@pytest.mark.parametrize("slug", EXAMPLE_SLUGS)
def test_example_runs_without_error(slug: str):
    """Each example must execute through the tracer without errors."""
    tracer = Tracer(max_steps=500)
    trace = tracer.execute(EXAMPLES[slug]["code"])

    assert trace.error is None, f"Example '{slug}' errored: {trace.error}"
    assert trace.total_steps > 0, f"Example '{slug}' produced 0 steps"


@pytest.mark.parametrize("slug", EXAMPLE_SLUGS)
def test_example_has_tensor_states(slug: str):
    """Each example should produce at least one step with tensor states."""
    tracer = Tracer(max_steps=500)
    trace = tracer.execute(EXAMPLES[slug]["code"])

    has_tensors = any(len(s.tensor_states) > 0 for s in trace.steps)
    assert has_tensors, f"Example '{slug}' has no steps with tensor states"


@pytest.mark.parametrize("slug", EXAMPLE_SLUGS)
def test_example_steps_have_valid_lines(slug: str):
    """Each step should have a positive line number."""
    tracer = Tracer(max_steps=500)
    trace = tracer.execute(EXAMPLES[slug]["code"])

    for step in trace.steps:
        assert step.line_number > 0, (
            f"Example '{slug}' step {step.step_id} has invalid line_number={step.line_number}"
        )


@pytest.mark.parametrize("slug", EXAMPLE_SLUGS)
def test_example_json_roundtrip(slug: str):
    """Each example's trace must survive JSON serialization."""
    from pytorch_tutor.schema import ExecutionTrace

    tracer = Tracer(max_steps=500)
    trace = tracer.execute(EXAMPLES[slug]["code"])

    json_str = trace.to_json()
    restored = ExecutionTrace.from_json(json_str)

    assert restored.total_steps == trace.total_steps
    assert len(restored.steps) == len(trace.steps)
