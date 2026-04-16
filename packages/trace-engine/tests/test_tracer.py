"""Tests for the core tracer — verify that stepping through PyTorch code works."""

import json
import pytest

from pytorch_tutor import Tracer, ExecutionTrace


class TestBasicTracing:
    """Test basic tensor operations produce correct traces."""

    def test_simple_tensor_ops(self):
        tracer = Tracer()
        trace = tracer.execute("""
import torch
x = torch.randn(3, 4)
y = x @ x.T
z = y.sum()
""")
        assert trace.error is None
        assert trace.total_steps > 0

        # Should have steps for import + 3 tensor operations
        # (import may or may not produce a checkpoint depending on AST rewriting)
        assert len(trace.steps) >= 3

        # Find the step where x is created
        x_steps = [s for s in trace.steps if any(t.name == "x" for t in s.tensor_states)]
        assert len(x_steps) > 0

        x_tensor = next(t for t in x_steps[0].tensor_states if t.name == "x")
        assert x_tensor.shape == [3, 4]
        assert x_tensor.dtype == "float32"
        assert x_tensor.requires_grad is False

    def test_tensor_with_grad(self):
        tracer = Tracer()
        trace = tracer.execute("""
import torch
x = torch.randn(2, 3, requires_grad=True)
y = (x ** 2).sum()
""")
        assert trace.error is None

        # Find step where y exists
        y_steps = [s for s in trace.steps if any(t.name == "y" for t in s.tensor_states)]
        assert len(y_steps) > 0

        y_tensor = next(t for t in y_steps[-1].tensor_states if t.name == "y")
        assert y_tensor.requires_grad is True
        assert y_tensor.grad_fn is not None

    def test_computational_graph_captured(self):
        tracer = Tracer()
        trace = tracer.execute("""
import torch
x = torch.randn(2, 3, requires_grad=True)
y = x * 2
z = y.sum()
""")
        assert trace.error is None

        # The last step should have a computational graph
        last_step = trace.steps[-1]
        assert last_step.computational_graph is not None
        assert len(last_step.computational_graph.nodes) > 0
        assert len(last_step.computational_graph.edges) > 0

    def test_small_tensor_has_values(self):
        tracer = Tracer()
        trace = tracer.execute("""
import torch
x = torch.tensor([1.0, 2.0, 3.0])
""")
        assert trace.error is None

        x_steps = [s for s in trace.steps if any(t.name == "x" for t in s.tensor_states)]
        assert len(x_steps) > 0

        x_tensor = next(t for t in x_steps[0].tensor_states if t.name == "x")
        assert x_tensor.values is not None
        assert x_tensor.values == [1.0, 2.0, 3.0]

    def test_large_tensor_no_values(self):
        tracer = Tracer()
        trace = tracer.execute("""
import torch
x = torch.randn(100, 100)
""")
        assert trace.error is None

        x_steps = [s for s in trace.steps if any(t.name == "x" for t in s.tensor_states)]
        x_tensor = next(t for t in x_steps[0].tensor_states if t.name == "x")
        # 10000 elements > threshold, so no full values
        assert x_tensor.values is None
        # But stats should be present
        assert x_tensor.mean is not None
        assert x_tensor.std is not None


class TestTraceJson:
    """Test JSON serialization round-trip."""

    def test_roundtrip(self):
        tracer = Tracer()
        trace = tracer.execute("""
import torch
x = torch.tensor([1.0, 2.0])
y = x * 3
""")
        json_str = trace.to_json()

        # Should be valid JSON
        parsed = json.loads(json_str)
        assert parsed["code"] is not None
        assert len(parsed["steps"]) > 0

        # Round-trip through from_json
        restored = ExecutionTrace.from_json(json_str)
        assert restored.total_steps == trace.total_steps
        assert len(restored.steps) == len(trace.steps)


class TestErrorHandling:
    """Test that errors are captured gracefully."""

    def test_syntax_error(self):
        tracer = Tracer()
        trace = tracer.execute("def foo(:")
        assert trace.error is not None
        assert "SyntaxError" in trace.error

    def test_runtime_error(self):
        tracer = Tracer()
        trace = tracer.execute("""
import torch
x = torch.randn(3, 4)
y = torch.randn(5, 6)
z = x @ y  # shape mismatch
""")
        assert trace.error is not None
        # Should still have steps up to the error
        assert len(trace.steps) >= 2

    def test_max_steps_limit(self):
        tracer = Tracer(max_steps=5)
        trace = tracer.execute("""
import torch
for i in range(1000):
    x = torch.tensor(float(i))
""")
        # Should stop after max_steps
        assert len(trace.steps) <= 5
