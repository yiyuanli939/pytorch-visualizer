"""Serialize PyTorch's autograd computational graph into the trace schema."""

from __future__ import annotations

import torch

from pytorch_tutor.schema import ComputationalGraph, GraphNode, GraphEdge


def _node_id(grad_fn: object) -> str:
    """Create a stable ID for a grad_fn node."""
    return f"{type(grad_fn).__name__}_{id(grad_fn)}"


def capture_graph(tensor: torch.Tensor) -> ComputationalGraph:
    """Walk backward from a tensor's grad_fn to build the computational graph.

    Returns a ComputationalGraph with all reachable nodes and edges.
    """
    if tensor.grad_fn is None:
        return ComputationalGraph()

    nodes: dict[str, GraphNode] = {}
    edges: list[GraphEdge] = []
    visited: set[int] = set()

    def walk(grad_fn: object) -> str:
        fn_id = id(grad_fn)
        node_id = _node_id(grad_fn)

        if fn_id in visited:
            return node_id
        visited.add(fn_id)

        # Determine node type
        name = type(grad_fn).__name__
        if name == "AccumulateGrad":
            node_type = "parameter"
            # Try to get the variable (parameter tensor)
            variable = getattr(grad_fn, "variable", None)
            shape = list(variable.shape) if variable is not None else None
        else:
            node_type = "operation"
            shape = None

        nodes[node_id] = GraphNode(
            id=node_id,
            label=name,
            node_type=node_type,
            tensor_shape=shape,
        )

        # Walk children
        for child, _ in grad_fn.next_functions:
            if child is not None:
                child_id = walk(child)
                edges.append(GraphEdge(source=child_id, target=node_id))

        return node_id

    root_id = walk(tensor.grad_fn)

    # Add the output tensor node
    output_id = f"output_{id(tensor)}"
    nodes[output_id] = GraphNode(
        id=output_id,
        label="output",
        node_type="output",
        tensor_shape=list(tensor.shape),
    )
    edges.append(GraphEdge(source=root_id, target=output_id))

    return ComputationalGraph(
        nodes=list(nodes.values()),
        edges=edges,
        highlighted_node=root_id,
    )


def capture_graph_from_variables(
    local_vars: dict[str, object],
) -> ComputationalGraph | None:
    """Scan local variables for tensors with grad_fn and capture the largest graph."""
    best_tensor = None
    best_depth = 0

    for value in local_vars.values():
        if isinstance(value, torch.Tensor) and value.grad_fn is not None:
            # Estimate graph depth by counting nodes
            depth = _estimate_depth(value.grad_fn)
            if depth > best_depth:
                best_depth = depth
                best_tensor = value

    if best_tensor is not None:
        return capture_graph(best_tensor)
    return None


def _estimate_depth(grad_fn: object, visited: set | None = None) -> int:
    """Quickly estimate the number of nodes reachable from grad_fn."""
    if visited is None:
        visited = set()
    fn_id = id(grad_fn)
    if fn_id in visited:
        return 0
    visited.add(fn_id)
    count = 1
    for child, _ in grad_fn.next_functions:
        if child is not None:
            count += _estimate_depth(child, visited)
    return count
