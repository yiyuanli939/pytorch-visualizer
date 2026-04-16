"""Capture tensor metadata and statistics without storing full values (unless small)."""

from __future__ import annotations

import torch

from pytorch_tutor.schema import TensorState

# Tensors with fewer than this many elements get full values captured
SMALL_TENSOR_THRESHOLD = 100

# Number of histogram bins
HISTOGRAM_BINS = 32


def capture_tensor(name: str, tensor: torch.Tensor) -> TensorState:
    """Capture a snapshot of a tensor's metadata and statistics.

    For small tensors (< SMALL_TENSOR_THRESHOLD elements), full values are included.
    For all tensors, we capture shape, dtype, device, grad info, and distribution stats.
    """
    shape = list(tensor.shape)
    dtype = str(tensor.dtype).replace("torch.", "")
    device = str(tensor.device)
    requires_grad = tensor.requires_grad
    grad_fn = type(tensor.grad_fn).__name__ if tensor.grad_fn else None

    # Detach and move to CPU for stats computation
    t = tensor.detach().float()
    if t.device.type != "cpu":
        t = t.cpu()

    numel = t.numel()

    # Stats
    t_min = t_max = t_mean = t_std = None
    histogram = histogram_edges = None
    values = None

    if numel > 0:
        t_flat = t.reshape(-1)
        finite = t_flat[torch.isfinite(t_flat)]
        stats_tensor = finite if finite.numel() > 0 else None

        if stats_tensor is not None:
            t_min = float(stats_tensor.min())
            t_max = float(stats_tensor.max())
            t_mean = float(stats_tensor.mean())
            t_std = float(stats_tensor.std()) if stats_tensor.numel() > 1 else 0.0

            # Histogram
            if stats_tensor.numel() > 1 and t_min != t_max:
                hist = torch.histogram(stats_tensor, bins=HISTOGRAM_BINS)
                histogram = hist.hist.tolist()
                histogram_edges = hist.bin_edges.tolist()

        # Full values for small tensors
        if numel <= SMALL_TENSOR_THRESHOLD:
            values = t.tolist()

    return TensorState(
        name=name,
        shape=shape,
        dtype=dtype,
        device=device,
        requires_grad=requires_grad,
        grad_fn=grad_fn,
        min=t_min,
        max=t_max,
        mean=t_mean,
        std=t_std,
        histogram=histogram,
        histogram_edges=histogram_edges,
        values=values,
    )


def capture_variable(name: str, value: object) -> TensorState | None:
    """If value is a tensor, capture it. Otherwise return None."""
    if isinstance(value, torch.Tensor):
        return capture_tensor(name, value)
    return None
