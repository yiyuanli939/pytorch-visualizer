"""Core tracer — orchestrates AST rewriting, execution, and state capture.

This is the main entry point. Usage:

    from pytorch_tutor import Tracer

    tracer = Tracer()
    trace = tracer.execute('''
    import torch
    x = torch.randn(3, 4)
    y = x @ x.T
    z = y.sum()
    z.backward()
    ''')

    print(trace.to_json())
"""

from __future__ import annotations

import io
import sys
import contextlib
from typing import Any

import torch

from pytorch_tutor.schema import (
    ExecutionTrace,
    TraceStep,
    PythonState,
    StackFrame,
    TensorState,
    ComputationalGraph,
    TrainingMetrics,
)
from pytorch_tutor.ast_rewriter import rewrite, TRACER_VAR
from pytorch_tutor.tensor_capture import capture_tensor, capture_variable
from pytorch_tutor.graph_capture import capture_graph_from_variables


# Safety limits
MAX_STEPS = 1000
MAX_EXECUTION_TIME_SECONDS = 30


class Tracer:
    """Executes PyTorch code and produces an ExecutionTrace.

    The tracer works by:
    1. Rewriting the user's code AST to insert checkpoint calls after each line
    2. Executing the rewritten code in a controlled namespace
    3. At each checkpoint, capturing tensor state, Python state, and graph state
    4. Collecting all steps into an ExecutionTrace
    """

    def __init__(self, max_steps: int = MAX_STEPS):
        self.max_steps = max_steps
        self._steps: list[TraceStep] = []
        self._step_counter = 0
        self._stdout_buffer = io.StringIO()
        self._source_lines: list[str] = []
        self._stopped = False

    def _checkpoint(
        self,
        line_number: int,
        local_vars: dict[str, Any],
        code_text: str,
    ) -> None:
        """Called after each line of user code. Captures the current state.

        This method is injected into the user's code namespace as
        __pt_tracer__._checkpoint and called by the AST-rewritten code.
        """
        if self._stopped:
            return

        if self._step_counter >= self.max_steps:
            self._stopped = True
            return

        # Capture tensor states for all tensor variables in scope
        tensor_states: list[TensorState] = []
        for name, value in local_vars.items():
            if name.startswith("_"):
                continue
            ts = capture_variable(name, value)
            if ts is not None:
                tensor_states.append(ts)

        # Capture Python state (non-tensor variables as repr strings)
        python_globals: dict[str, str] = {}
        for name, value in local_vars.items():
            if name.startswith("_"):
                continue
            if isinstance(value, torch.Tensor):
                python_globals[name] = f"Tensor(shape={list(value.shape)}, dtype={value.dtype})"
            elif not callable(value) and not isinstance(value, type):
                try:
                    r = repr(value)
                    if len(r) > 200:
                        r = r[:200] + "..."
                    python_globals[name] = r
                except Exception:
                    python_globals[name] = "<unrepresentable>"

        python_state = PythonState(
            globals=python_globals,
            stdout=self._stdout_buffer.getvalue(),
        )

        # Capture computational graph (from the "most complex" tensor in scope)
        comp_graph = capture_graph_from_variables(local_vars)

        step = TraceStep(
            step_id=self._step_counter,
            line_number=line_number,
            event_type="line",
            code_context=code_text,
            python_state=python_state,
            tensor_states=tensor_states,
            computational_graph=comp_graph,
        )

        self._steps.append(step)
        self._step_counter += 1

    def execute(self, source: str) -> ExecutionTrace:
        """Execute PyTorch source code and return the execution trace.

        Args:
            source: Python source code string containing PyTorch operations.

        Returns:
            An ExecutionTrace containing all captured steps.
        """
        self._steps = []
        self._step_counter = 0
        self._stopped = False
        self._stdout_buffer = io.StringIO()
        self._source_lines = source.strip().splitlines()

        # Rewrite AST to insert checkpoints
        try:
            rewritten = rewrite(source)
        except SyntaxError as e:
            return ExecutionTrace(
                code=source,
                error=f"SyntaxError: {e}",
            )

        # Compile the rewritten code
        try:
            compiled = compile(rewritten, "<pytorch-tutor>", "exec")
        except SyntaxError as e:
            return ExecutionTrace(
                code=source,
                error=f"CompilationError: {e}",
            )

        # Build execution namespace
        namespace: dict[str, Any] = {
            TRACER_VAR: self,
            "__builtins__": __builtins__,
        }

        # Execute with stdout capture
        error_msg = None
        try:
            with contextlib.redirect_stdout(self._stdout_buffer):
                exec(compiled, namespace)
        except Exception as e:
            error_msg = f"{type(e).__name__}: {e}"

        trace = ExecutionTrace(
            code=source,
            total_steps=len(self._steps),
            steps=self._steps,
            error=error_msg,
            stdout=self._stdout_buffer.getvalue(),
        )

        return trace
