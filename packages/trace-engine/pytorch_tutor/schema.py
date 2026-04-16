"""Trace format dataclasses — the contract between trace engine and frontend."""

from __future__ import annotations

import json
from dataclasses import dataclass, field, asdict
from typing import Any


@dataclass
class TensorState:
    """Snapshot of a single tensor's metadata and statistics."""

    name: str
    shape: list[int]
    dtype: str
    device: str
    requires_grad: bool
    grad_fn: str | None = None
    # Statistics (always captured)
    min: float | None = None
    max: float | None = None
    mean: float | None = None
    std: float | None = None
    # Histogram bins for distribution visualization
    histogram: list[float] | None = None
    histogram_edges: list[float] | None = None
    # Full values for small tensors (< 100 elements)
    values: list[Any] | None = None


@dataclass
class StackFrame:
    """A single frame in the Python call stack."""

    func_name: str
    locals: dict[str, str]  # name -> repr string (not full objects, to stay compact)


@dataclass
class PythonState:
    """Python-level state at a single execution step (like Python Tutor)."""

    globals: dict[str, str]  # name -> repr string
    stack_frames: list[StackFrame] = field(default_factory=list)
    stdout: str = ""


@dataclass
class GraphNode:
    """A node in the autograd computational graph."""

    id: str
    label: str  # e.g. "AddmmBackward0", "AccumulateGrad"
    node_type: str  # "operation", "parameter", "input", "output"
    tensor_shape: list[int] | None = None


@dataclass
class GraphEdge:
    """An edge in the autograd computational graph."""

    source: str  # node id
    target: str  # node id


@dataclass
class ComputationalGraph:
    """Snapshot of the autograd DAG at a given step."""

    nodes: list[GraphNode] = field(default_factory=list)
    edges: list[GraphEdge] = field(default_factory=list)
    highlighted_node: str | None = None  # which node is "active"


@dataclass
class LayerActivation:
    """Activation data for a single nn.Module layer."""

    module_name: str
    module_type: str  # e.g. "Linear", "Conv2d", "ReLU"
    input_shape: list[list[int]]  # list because modules can have multiple inputs
    output_shape: list[int]
    activation_stats: dict[str, float] | None = None  # min, max, mean, std


@dataclass
class GradientInfo:
    """Gradient information for a named parameter."""

    param_name: str
    shape: list[int]
    min: float
    max: float
    mean: float
    std: float
    norm: float


@dataclass
class TrainingMetrics:
    """Training loop state at a given step."""

    loss: float | None = None
    epoch: int | None = None
    batch: int | None = None
    lr: float | None = None


@dataclass
class TraceStep:
    """A single step in the execution trace — the fundamental unit."""

    step_id: int
    line_number: int
    event_type: str  # "line", "module_forward", "module_backward", "optimizer_step", "epoch_end"
    code_context: str  # the actual line of code

    # Python-level state
    python_state: PythonState | None = None

    # Tensor-level state
    tensor_states: list[TensorState] = field(default_factory=list)

    # Computational graph state
    computational_graph: ComputationalGraph | None = None

    # Layer activation data (populated during module_forward events)
    layer_activations: list[LayerActivation] = field(default_factory=list)

    # Gradient data (populated during backward/optimizer_step events)
    gradients: list[GradientInfo] = field(default_factory=list)

    # Training metrics
    training_metrics: TrainingMetrics | None = None


@dataclass
class ExecutionTrace:
    """Complete execution trace — the top-level data structure sent to the frontend."""

    code: str  # original source code
    total_steps: int = 0
    steps: list[TraceStep] = field(default_factory=list)
    error: str | None = None  # set if execution raised an exception
    stdout: str = ""  # captured stdout

    def to_json(self) -> str:
        return json.dumps(asdict(self), default=str)

    @classmethod
    def from_json(cls, data: str) -> ExecutionTrace:
        raw = json.loads(data)
        # Reconstruct dataclasses from dicts
        steps = []
        for s in raw.get("steps", []):
            # Reconstruct nested dataclasses
            ps = s.get("python_state")
            python_state = None
            if ps:
                frames = [StackFrame(**f) for f in ps.get("stack_frames", [])]
                python_state = PythonState(
                    globals=ps.get("globals", {}),
                    stack_frames=frames,
                    stdout=ps.get("stdout", ""),
                )

            tensor_states = [TensorState(**t) for t in s.get("tensor_states", [])]

            cg = s.get("computational_graph")
            comp_graph = None
            if cg:
                nodes = [GraphNode(**n) for n in cg.get("nodes", [])]
                edges = [GraphEdge(**e) for e in cg.get("edges", [])]
                comp_graph = ComputationalGraph(
                    nodes=nodes,
                    edges=edges,
                    highlighted_node=cg.get("highlighted_node"),
                )

            layer_activations = [
                LayerActivation(**la) for la in s.get("layer_activations", [])
            ]
            gradients = [GradientInfo(**g) for g in s.get("gradients", [])]

            tm = s.get("training_metrics")
            training_metrics = TrainingMetrics(**tm) if tm else None

            steps.append(
                TraceStep(
                    step_id=s["step_id"],
                    line_number=s["line_number"],
                    event_type=s["event_type"],
                    code_context=s.get("code_context", ""),
                    python_state=python_state,
                    tensor_states=tensor_states,
                    computational_graph=comp_graph,
                    layer_activations=layer_activations,
                    gradients=gradients,
                    training_metrics=training_metrics,
                )
            )

        return cls(
            code=raw["code"],
            total_steps=raw.get("total_steps", len(steps)),
            steps=steps,
            error=raw.get("error"),
            stdout=raw.get("stdout", ""),
        )
