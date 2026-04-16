"""GET /examples — Pre-built example code snippets grouped by category."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException

router = APIRouter()

# Pre-built example code snippets
EXAMPLES: dict[str, dict] = {
    # ── Fundamentals ─────────────────────────────────────────────
    "tensor-basics": {
        "title": "Tensor Basics",
        "description": "Create tensors, perform operations, observe shapes",
        "category": "fundamentals",
        "code": """\
import torch

# Create a 2D tensor
x = torch.randn(3, 4)

# Matrix multiplication: (3,4) @ (4,3) = (3,3)
y = x @ x.T

# Reduce to scalar
z = y.sum()

# Element-wise operations
a = torch.tensor([1.0, 2.0, 3.0, 4.0])
b = torch.tensor([10.0, 20.0, 30.0, 40.0])
c = a + b
d = a * b
""",
    },
    "autograd-basics": {
        "title": "Autograd 101",
        "description": "Watch the computational graph build and gradients flow",
        "category": "fundamentals",
        "code": """\
import torch

# Create a tensor that tracks gradients
x = torch.tensor([2.0, 3.0], requires_grad=True)

# Build a computation graph
y = x * 3
z = y ** 2
loss = z.sum()

# Backpropagate — watch gradients flow!
loss.backward()

# x.grad now holds d(loss)/d(x)
grad = x.grad
""",
    },
    "activation-functions": {
        "title": "Activation Functions",
        "description": "Compare how ReLU, Sigmoid, Tanh, and GELU transform values",
        "category": "fundamentals",
        "code": """\
import torch
import torch.nn.functional as F

# Input values from -3 to 3
x = torch.linspace(-3, 3, 13)

# Each activation reshapes the distribution differently
relu_out = F.relu(x)
sigmoid_out = torch.sigmoid(x)
tanh_out = torch.tanh(x)
gelu_out = F.gelu(x)
leaky_out = F.leaky_relu(x, negative_slope=0.1)
""",
    },
    "loss-functions": {
        "title": "Loss Functions",
        "description": "Compare MSE, CrossEntropy, L1, and Huber loss on the same data",
        "category": "fundamentals",
        "code": """\
import torch
import torch.nn.functional as F

# Predictions and targets
pred = torch.tensor([2.5, 0.5, 2.1, 1.5])
target = torch.tensor([3.0, -0.5, 2.0, 1.0])

# Regression losses
mse = F.mse_loss(pred, target)
l1 = F.l1_loss(pred, target)
huber = F.huber_loss(pred, target)

# Classification loss
logits = torch.tensor([[2.0, 1.0, 0.1], [0.5, 2.5, 0.3]])
labels = torch.tensor([0, 1])
ce_loss = F.cross_entropy(logits, labels)
""",
    },
    "broadcasting": {
        "title": "Broadcasting Rules",
        "description": "See how PyTorch expands shapes during element-wise operations",
        "category": "fundamentals",
        "code": """\
import torch

# Column vector (3,1) + row vector (1,4) = matrix (3,4)
col = torch.tensor([[1.0], [2.0], [3.0]])
row = torch.tensor([[10.0, 20.0, 30.0, 40.0]])
result = col + row

# Scalar broadcasts to any shape
x = torch.randn(2, 3)
shifted = x + 5.0
scaled = x * 0.1

# 3D broadcasting: (2,3,1) + (4,) = (2,3,4)
a = torch.randn(2, 3, 1)
b = torch.tensor([1.0, 2.0, 3.0, 4.0])
c = a + b
""",
    },
    "reshape-view": {
        "title": "Reshaping & Views",
        "description": "Reshape, view, permute, squeeze, and unsqueeze tensors",
        "category": "fundamentals",
        "code": """\
import torch

x = torch.arange(24.0)

# Reshape into different shapes (same data)
mat = x.reshape(4, 6)
cube = x.reshape(2, 3, 4)

# View (shares memory) vs reshape
v = x.view(6, 4)

# Permute reorders dimensions
perm = cube.permute(2, 0, 1)

# Squeeze removes size-1 dims, unsqueeze adds them
y = torch.randn(1, 3, 1, 4)
squeezed = y.squeeze()
expanded = squeezed.unsqueeze(0)

# Flatten for feeding into a linear layer
flat = cube.flatten()
""",
    },
    # ── Neural Networks ──────────────────────────────────────────
    "simple-mlp": {
        "title": "Simple Neural Network",
        "description": "A minimal MLP forward pass with loss and backward",
        "category": "neural-networks",
        "code": """\
import torch
import torch.nn as nn

# Define a simple 2-layer MLP
model = nn.Sequential(
    nn.Linear(4, 8),
    nn.ReLU(),
    nn.Linear(8, 2),
)

# Create a batch of inputs
x = torch.randn(3, 4)

# Forward pass — watch data flow through layers
output = model(x)

# Compute loss
target = torch.tensor([0, 1, 0])
loss = nn.functional.cross_entropy(output, target)

# Backward pass — watch gradients flow back
loss.backward()
""",
    },
    "cnn-basics": {
        "title": "CNN Basics",
        "description": "Convolution, ReLU, pooling, and flatten — see how image shapes transform",
        "category": "neural-networks",
        "code": """\
import torch
import torch.nn as nn

# Simulate a batch of 2 grayscale 8x8 images
images = torch.randn(2, 1, 8, 8)

# Conv2d: 1 input channel -> 4 output channels, 3x3 kernel
conv = nn.Conv2d(1, 4, kernel_size=3, padding=1)
conv_out = conv(images)

# ReLU activation
relu_out = torch.relu(conv_out)

# MaxPool2d: halve spatial dimensions
pool = nn.MaxPool2d(2)
pool_out = pool(relu_out)

# Flatten for the classifier
flat = pool_out.flatten(start_dim=1)

# Linear classifier
classifier = nn.Linear(flat.shape[1], 3)
logits = classifier(flat)
""",
    },
    "rnn-lstm": {
        "title": "RNN/LSTM Sequences",
        "description": "Process a sequence through LSTM and watch hidden states evolve",
        "category": "neural-networks",
        "code": """\
import torch
import torch.nn as nn

# LSTM: input_size=4, hidden_size=8, 1 layer
lstm = nn.LSTM(input_size=4, hidden_size=8, batch_first=True)

# Batch of 2 sequences, each length 5, with 4 features
x = torch.randn(2, 5, 4)

# Forward pass returns output and (hidden, cell) states
output, (h_n, c_n) = lstm(x)

# output shape: (batch, seq_len, hidden_size)
# h_n shape: (num_layers, batch, hidden_size)
# c_n shape: (num_layers, batch, hidden_size)

# Use final hidden state for classification
classifier = nn.Linear(8, 3)
logits = classifier(h_n.squeeze(0))
""",
    },
    # ── Training ─────────────────────────────────────────────────
    "training-loop": {
        "title": "Training Loop",
        "description": "A complete training loop with optimizer",
        "category": "training",
        "code": """\
import torch
import torch.nn as nn

# Simple model
model = nn.Sequential(nn.Linear(2, 4), nn.ReLU(), nn.Linear(4, 1))
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)

# Toy dataset: learn y = x1 + x2
X = torch.randn(16, 2)
y = X.sum(dim=1, keepdim=True)

# Training loop
for epoch in range(5):
    pred = model(X)
    loss = nn.functional.mse_loss(pred, y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
""",
    },
    "optimizer-comparison": {
        "title": "Optimizers Compared",
        "description": "See how SGD, Adam, and AdamW update parameters differently",
        "category": "training",
        "code": """\
import torch
import torch.nn as nn

# Shared data
X = torch.randn(8, 2)
y = (X[:, 0] * 2 + X[:, 1] * 3).unsqueeze(1)

# Train with SGD for 3 steps
model_sgd = nn.Linear(2, 1)
opt_sgd = torch.optim.SGD(model_sgd.parameters(), lr=0.01)
for i in range(3):
    loss = nn.functional.mse_loss(model_sgd(X), y)
    opt_sgd.zero_grad()
    loss.backward()
    opt_sgd.step()
sgd_loss = nn.functional.mse_loss(model_sgd(X), y)

# Train with Adam for 3 steps
model_adam = nn.Linear(2, 1)
opt_adam = torch.optim.Adam(model_adam.parameters(), lr=0.01)
for i in range(3):
    loss = nn.functional.mse_loss(model_adam(X), y)
    opt_adam.zero_grad()
    loss.backward()
    opt_adam.step()
adam_loss = nn.functional.mse_loss(model_adam(X), y)
""",
    },
    # ── Advanced ─────────────────────────────────────────────────
    "gradient-accumulation": {
        "title": "Gradient Accumulation",
        "description": "See why zero_grad matters: gradients accumulate across backward calls",
        "category": "advanced",
        "code": """\
import torch

x = torch.tensor([1.0, 2.0, 3.0], requires_grad=True)

# First backward — gradients are set
y1 = (x ** 2).sum()
y1.backward()
grad_after_first = x.grad.clone()

# Second backward WITHOUT zero_grad — gradients accumulate!
y2 = (x * 3).sum()
y2.backward()
grad_accumulated = x.grad.clone()

# Now zero_grad and try again
x.grad.zero_()
y3 = (x * 3).sum()
y3.backward()
grad_fresh = x.grad.clone()
""",
    },
    "no-grad-context": {
        "title": "torch.no_grad",
        "description": "Compare graph building inside vs outside no_grad context",
        "category": "advanced",
        "code": """\
import torch

x = torch.tensor([1.0, 2.0], requires_grad=True)

# With gradient tracking — builds computational graph
y_tracked = x * 2 + 1
has_grad_fn = y_tracked.grad_fn is not None

# Without gradient tracking — no graph, faster
with torch.no_grad():
    y_no_grad = x * 2 + 1
    no_grad_fn = y_no_grad.grad_fn is None

# Inference mode (even more restrictive, slightly faster)
with torch.inference_mode():
    y_infer = x * 2 + 1
    infer_no_grad = y_infer.grad_fn is None
""",
    },
    "custom-autograd": {
        "title": "Custom Autograd Function",
        "description": "Define a custom forward/backward and watch gradients flow through it",
        "category": "advanced",
        "code": """\
import torch

class MyReLU(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x):
        ctx.save_for_backward(x)
        return x.clamp(min=0)

    @staticmethod
    def backward(ctx, grad_output):
        x, = ctx.saved_tensors
        grad = grad_output * (x > 0).float()
        return grad

# Use the custom function
x = torch.randn(5, requires_grad=True)
y = MyReLU.apply(x)
loss = y.sum()
loss.backward()
grad = x.grad
""",
    },
}


@router.get("")
async def list_examples():
    """List all available examples."""
    return [
        {
            "slug": slug,
            "title": ex["title"],
            "description": ex["description"],
            "category": ex["category"],
        }
        for slug, ex in EXAMPLES.items()
    ]


@router.get("/{slug}")
async def get_example(slug: str):
    """Get an example's code and metadata."""
    if slug not in EXAMPLES:
        raise HTTPException(status_code=404, detail=f"Example '{slug}' not found")
    return {**EXAMPLES[slug], "slug": slug}
