"""Tutorial content with step-synced annotations.

Each annotation's step_range maps to trace step indices so the frontend
can show the right explanation as the user steps through the code.

Step indices were determined by running each tutorial's code through the
tracer and noting which steps correspond to which concepts.
"""

TUTORIALS: dict[str, dict] = {
    # ══════════════════════════════════════════════════════════
    # EXISTING TUTORIALS (original 3)
    # ══════════════════════════════════════════════════════════
    "intro-tensors": {
        "title": "Your First Tensors",
        "description": "Learn how to create tensors, perform operations, and understand shapes.",
        "category": "getting-started",
        "estimated_minutes": 3,
        "prerequisites": [],
        "code": """\
import torch
x = torch.randn(3, 4)
y = x @ x.T
z = y.sum()
a = torch.tensor([1.0, 2.0, 3.0, 4.0])
b = torch.tensor([10.0, 20.0, 30.0, 40.0])
c = a + b
d = a * b
""",
        "annotations": [
            {"step_range": [0, 0], "title": "Importing PyTorch", "explanation": "Every PyTorch program starts with `import torch`."},
            {"step_range": [1, 1], "title": "Creating a Random Tensor", "explanation": "`torch.randn(3, 4)` creates a 3x4 matrix filled with random values from a normal distribution (mean=0, std=1). Look at the Tensor Inspector — notice the shape [3, 4]."},
            {"step_range": [2, 2], "title": "Matrix Multiplication", "explanation": "`x @ x.T` multiplies x (3x4) by its transpose (4x3), producing a 3x3 matrix. This is the fundamental operation behind neural networks."},
            {"step_range": [3, 3], "title": "Reducing to a Scalar", "explanation": "`.sum()` reduces the entire tensor to a single number. Notice y's shape was [3, 3] but z's shape is [] (a scalar)."},
            {"step_range": [4, 5], "title": "Creating Tensors from Lists", "explanation": "`torch.tensor([...])` creates a tensor from a Python list with specific known values."},
            {"step_range": [6, 7], "title": "Element-wise Operations", "explanation": "`a + b` and `a * b` operate element-by-element. Compare the values of c and d with a and b."},
        ],
    },
    "understanding-autograd": {
        "title": "How Autograd Works",
        "description": "See the computational graph build during forward pass and gradients flow during backward.",
        "category": "getting-started",
        "estimated_minutes": 5,
        "prerequisites": ["intro-tensors"],
        "code": """\
import torch
x = torch.tensor([2.0, 3.0], requires_grad=True)
y = x * 3
z = y ** 2
loss = z.sum()
loss.backward()
grad = x.grad
""",
        "annotations": [
            {"step_range": [0, 0], "title": "Setup", "explanation": "We start by importing PyTorch."},
            {"step_range": [1, 1], "title": "Gradient Tracking", "explanation": "`requires_grad=True` tells PyTorch to record every operation. Notice the orange 'leaf' badge in the inspector."},
            {"step_range": [2, 3], "title": "Building the Graph", "explanation": "Each operation (multiply, power) adds a node to the computational graph. Watch the Computational Graph panel grow."},
            {"step_range": [4, 4], "title": "Creating the Loss", "explanation": "`.sum()` reduces to a scalar — required for `.backward()`. The full chain: x → Mul → Pow → Sum."},
            {"step_range": [5, 5], "title": "Backward Pass", "explanation": "`.backward()` applies the chain rule in reverse. d(loss)/d(x) = 18x. For x=[2,3], gradients should be [36, 54]."},
            {"step_range": [6, 6], "title": "Inspecting Gradients", "explanation": "`x.grad` contains [36.0, 54.0] — matching 18*2=36 and 18*3=54. This is how neural networks learn!"},
        ],
    },
    "your-first-neural-net": {
        "title": "Building a Neural Network",
        "description": "Create an MLP, run a forward pass, compute loss, and backpropagate.",
        "category": "neural-networks",
        "estimated_minutes": 5,
        "prerequisites": ["intro-tensors", "understanding-autograd"],
        "code": """\
import torch
import torch.nn as nn
model = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 2))
x = torch.randn(3, 4)
output = model(x)
target = torch.tensor([0, 1, 0])
loss = nn.functional.cross_entropy(output, target)
loss.backward()
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "`torch` for tensors, `torch.nn` for neural network building blocks."},
            {"step_range": [2, 2], "title": "Defining the Model", "explanation": "`nn.Sequential` chains layers: Linear(4→8) → ReLU → Linear(8→2). This is a 2-layer MLP."},
            {"step_range": [3, 3], "title": "Input Data", "explanation": "Batch of 3 samples, each with 4 features — shape [3, 4]."},
            {"step_range": [4, 4], "title": "Forward Pass", "explanation": "`model(x)` flows data through all layers: [3,4]→[3,8]→[3,8]→[3,2]. Output = 2 class scores per sample."},
            {"step_range": [5, 6], "title": "Loss Computation", "explanation": "Cross-entropy measures prediction error. `target = [0, 1, 0]` = class labels for each sample. Loss is a scalar."},
            {"step_range": [7, 7], "title": "Backward Pass", "explanation": "`.backward()` computes gradients for all model parameters. Next step would be `optimizer.step()`."},
        ],
    },
    # ══════════════════════════════════════════════════════════
    # BATCH 1: FOUNDATIONS
    # ══════════════════════════════════════════════════════════
    "foundations-operations": {
        "title": "Tensor Operations & Matrix Multiply",
        "description": "Scalar math, matrix multiplication, dot products, and aggregations.",
        "category": "getting-started",
        "estimated_minutes": 3,
        "prerequisites": [],
        "code": """\
import torch
a = torch.tensor(3.0)
b = torch.tensor(7.0)
c = a + b
d = a * b
x = torch.randn(2, 3)
w = torch.randn(3, 4)
out = x @ w
v1 = torch.tensor([1.0, 2.0, 3.0])
v2 = torch.tensor([4.0, 5.0, 6.0])
dot = torch.dot(v1, v2)
total = x.sum()
col_mean = x.mean(dim=0)
row_max = x.max(dim=1)
""",
        "annotations": [
            {"step_range": [0, 0], "title": "Importing PyTorch", "explanation": "Every PyTorch program starts with `import torch`. This gives us access to all tensor operations."},
            {"step_range": [1, 4], "title": "Scalar Arithmetic", "explanation": "Tensors can hold single values (scalars). `a + b` and `a * b` work element-wise, just like Python numbers but tracked by autograd. In the Tensor Inspector, notice these have shape [] (0-dimensional). c should be 10.0 and d should be 21.0."},
            {"step_range": [5, 7], "title": "Matrix Multiplication", "explanation": "Matrix multiplication is the core operation of neural networks. `x @ w` multiplies a (2,3) matrix by a (3,4) matrix, producing a (2,4) result. The inner dimensions (3) must match and are contracted. Every nn.Linear layer performs exactly this operation. Watch the shape change in the inspector: (2,3) @ (3,4) = (2,4)."},
            {"step_range": [8, 10], "title": "Dot Product", "explanation": "`torch.dot(v1, v2)` computes the sum of element-wise products of two 1D tensors: 1*4 + 2*5 + 3*6 = 32. The result is a scalar. Dot products measure similarity between vectors and appear throughout attention mechanisms. Expand `dot` in the inspector to verify the value."},
            {"step_range": [11, 13], "title": "Aggregations", "explanation": "`sum()` reduces the entire tensor to a single scalar. `mean(dim=0)` averages across rows, producing one value per column (shape changes from (2,3) to (3,)). `max(dim=1)` finds the maximum in each row, returning both values and indices. Aggregations are used everywhere: loss computation, pooling layers, and metrics."},
        ],
    },
    "foundations-reshaping": {
        "title": "Reshaping, Stacking, Squeezing",
        "description": "Change tensor shapes without changing data: reshape, view, squeeze, stack, cat.",
        "category": "getting-started",
        "estimated_minutes": 3,
        "prerequisites": [],
        "code": """\
import torch
x = torch.arange(12.0)
mat = x.reshape(3, 4)
v = x.view(4, 3)
expanded = mat.unsqueeze(0)
squeezed = expanded.squeeze(0)
a = torch.ones(3)
b = torch.zeros(3)
stacked = torch.stack([a, b, a])
catted = torch.cat([a, b])
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Creating Sequential Data", "explanation": "`torch.arange(12)` creates a 1D tensor [0, 1, 2, ..., 11] with 12 elements. Expand x in the Tensor Inspector to see all values and notice the shape [12]. This is the raw data we will reshape into different configurations."},
            {"step_range": [2, 3], "title": "Reshape vs View", "explanation": "Both `reshape(3, 4)` and `view(4, 3)` rearrange the same 12 elements into new shapes without copying data. The key difference: `view` requires the tensor to be stored contiguously in memory, while `reshape` works regardless. Check the inspector to see the same 12 values arranged as 3x4 and 4x3."},
            {"step_range": [4, 5], "title": "Adding & Removing Dimensions", "explanation": "`unsqueeze(0)` adds a size-1 dimension at position 0, changing shape from (3,4) to (1,3,4). `squeeze(0)` removes that size-1 dimension, going back to (3,4). These are essential for matching shapes in batch operations and broadcasting. Watch the shape changes in the inspector."},
            {"step_range": [6, 8], "title": "Stacking Tensors", "explanation": "`torch.stack([a, b, a])` creates a NEW dimension and stacks the tensors along it. Three tensors of shape (3,) become one tensor of shape (3,3). This is how you build batches from individual samples. Each input becomes a row in the output."},
            {"step_range": [9, 9], "title": "Concatenating", "explanation": "`torch.cat([a, b])` joins tensors along an EXISTING dimension. Two tensors of shape (3,) become one tensor of shape (6,). Unlike stack, cat does not add a new dimension. Use cat to combine sequences or features side by side."},
        ],
    },
    "foundations-workflow": {
        "title": "The PyTorch Workflow",
        "description": "The complete cycle: data → model → loss → backward → optimizer → evaluate.",
        "category": "getting-started",
        "estimated_minutes": 5,
        "prerequisites": ["foundations-operations", "foundations-autograd"],
        "code": """\
import torch
import torch.nn as nn
X = torch.tensor([[1.0], [2.0], [3.0], [4.0]])
y = torch.tensor([[3.0], [5.0], [7.0], [9.0]])
model = nn.Linear(1, 1)
loss_fn = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)
for step in range(3):
    pred = model(X)
    loss = loss_fn(pred, y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
with torch.no_grad():
    final_pred = model(X)
""",
        "annotations": [
            {"step_range": [0, 3], "title": "Step 1: Prepare Data", "explanation": "We import PyTorch and define our dataset. X contains inputs [1, 2, 3, 4] and y contains targets [3, 5, 7, 9]. The pattern is y = 2x + 1. The model must discover this relationship from the data alone. Both are shaped (4,1) -- 4 samples, 1 feature each."},
            {"step_range": [4, 6], "title": "Step 2: Create Model + Loss + Optimizer", "explanation": "`nn.Linear(1, 1)` learns y = w*x + b (one weight, one bias). `MSELoss` measures prediction error as the average of squared differences. `SGD` updates weights by subtracting lr * gradient. These three components form the foundation of every PyTorch training pipeline."},
            {"step_range": [7, 11], "title": "Step 3: Training Iteration 1", "explanation": "The training loop: (1) forward pass computes predictions, (2) loss measures error, (3) zero_grad clears old gradients, (4) backward computes new gradients, (5) step updates weights. Watch the loss value in the Tensor Inspector -- this is the starting error before any real learning."},
            {"step_range": [12, 16], "title": "Training Iteration 2", "explanation": "Same five steps repeated. The loss should be smaller than iteration 1 because the optimizer adjusted the weights. Compare the loss values across iterations in the Tensor Inspector to see the model improving."},
            {"step_range": [17, 22], "title": "Training Iteration 3", "explanation": "The loss continues to decrease. After three iterations the weights should be approaching w=2.0 and b=1.0. In practice you would run hundreds or thousands of iterations for full convergence."},
            {"step_range": [23, 24], "title": "Step 4: Evaluate", "explanation": "`torch.no_grad()` disables gradient tracking during inference -- no computational graph is built, saving memory and compute. Check final_pred in the inspector to see how close the model's predictions are to the true y = 2x + 1 values after just 3 training steps."},
        ],
    },
    "foundations-loss-optim": {
        "title": "Loss Functions & Optimizers",
        "description": "Compare MSE and L1 loss, then see how backward() computes gradients.",
        "category": "getting-started",
        "estimated_minutes": 4,
        "prerequisites": ["foundations-workflow"],
        "code": """\
import torch
import torch.nn as nn
pred = torch.tensor([2.5, 0.5, 2.1], requires_grad=True)
target = torch.tensor([3.0, 0.0, 2.0])
mse = nn.MSELoss()
loss_mse = mse(pred, target)
l1 = nn.L1Loss()
loss_l1 = l1(pred, target)
loss_mse.backward()
grad = pred.grad
""",
        "annotations": [
            {"step_range": [0, 3], "title": "Predictions and Targets", "explanation": "We create prediction and target tensors. `pred` has `requires_grad=True` so PyTorch will track operations and compute gradients. The predictions are close but not exactly matching the targets -- the loss functions will quantify this error. Expand both in the inspector to compare values."},
            {"step_range": [4, 5], "title": "MSE Loss", "explanation": "Mean Squared Error computes the average of (pred - target)^2. It penalizes large errors quadratically: an error of 2 costs 4x more than an error of 1. This makes MSE sensitive to outliers but good for regression tasks. Inspect loss_mse in the Tensor Inspector to see the scalar result."},
            {"step_range": [6, 7], "title": "L1 Loss", "explanation": "Mean Absolute Error computes the average of |pred - target|. Unlike MSE, L1 treats all errors linearly -- an error of 2 costs exactly 2x more than an error of 1. This makes L1 more robust to outliers. Compare loss_l1 with loss_mse in the inspector to see the difference."},
            {"step_range": [8, 9], "title": "Backward: Computing Gradients", "explanation": "`backward()` computes d(mse_loss)/d(pred) -- the gradient tells us which direction and how much to adjust each prediction to reduce the loss. Inspect `grad` (which is `pred.grad`) to see the gradient values. Negative gradient means 'increase this prediction', positive means 'decrease it'."},
        ],
    },
    "foundations-classification": {
        "title": "Binary Classification",
        "description": "Build a binary classifier with Sigmoid and BCELoss.",
        "category": "getting-started",
        "estimated_minutes": 5,
        "prerequisites": ["foundations-loss-optim"],
        "code": """\
import torch
import torch.nn as nn
model = nn.Sequential(nn.Linear(2, 4), nn.ReLU(), nn.Linear(4, 1), nn.Sigmoid())
X = torch.tensor([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
y = torch.tensor([[0.0], [1.0], [1.0], [0.0]])
loss_fn = nn.BCELoss()
pred = model(X)
loss = loss_fn(pred, y)
loss.backward()
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Building a Binary Classifier", "explanation": "The model has 4 layers: Linear(2,4) expands the 2 input features to 4 hidden units, ReLU adds non-linearity, Linear(4,1) maps to a single output, and Sigmoid squashes the output to the range [0, 1] so it represents a probability. This architecture can learn non-linear decision boundaries."},
            {"step_range": [3, 5], "title": "XOR Dataset", "explanation": "XOR is the classic non-linear problem: output is 1 when inputs differ, 0 when they match. A single linear layer cannot solve XOR -- you need at least one hidden layer with non-linear activation. BCELoss (Binary Cross Entropy) is the standard loss for binary classification."},
            {"step_range": [6, 7], "title": "Forward Pass & Loss", "explanation": "The model produces probabilities for all 4 XOR inputs. Expand `pred` in the inspector to see 4 values between 0 and 1. Before training these are essentially random. BCELoss compares each predicted probability against the true label (0 or 1). Lower loss means better predictions."},
            {"step_range": [8, 8], "title": "Backward Pass", "explanation": "`.backward()` computes gradients for all model parameters (weights and biases in both linear layers). These gradients indicate how to adjust each parameter to reduce the loss. In a full training loop, you would call `optimizer.step()` to apply these updates, repeating until the model learns the XOR pattern."},
        ],
    },
    "foundations-multiclass": {
        "title": "Multi-class Classification",
        "description": "Logits, softmax probabilities, and cross-entropy loss for multiple classes.",
        "category": "getting-started",
        "estimated_minutes": 5,
        "prerequisites": ["foundations-classification"],
        "code": """\
import torch
import torch.nn as nn
import torch.nn.functional as F
model = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 3))
X = torch.randn(5, 4)
labels = torch.tensor([0, 1, 2, 1, 0])
logits = model(X)
probs = F.softmax(logits, dim=1)
loss = F.cross_entropy(logits, labels)
loss.backward()
""",
        "annotations": [
            {"step_range": [0, 5], "title": "Setup", "explanation": "We build a 3-class classifier: Linear(4,8) + ReLU + Linear(8,3). The final layer outputs 3 values (one per class) called logits. Our data has 5 samples with 4 features each, and labels are class indices [0, 1, 2]. Note: labels are integers, not one-hot vectors -- PyTorch cross_entropy expects this format."},
            {"step_range": [6, 6], "title": "Forward: Raw Logits", "explanation": "The model outputs unnormalized scores (logits) with shape [5, 3] -- 5 samples, 3 classes. These can be any real number: positive, negative, or zero. Higher logit means the model thinks that class is more likely. Expand `logits` in the inspector to see all 15 values."},
            {"step_range": [7, 7], "title": "Softmax: Logits to Probabilities", "explanation": "`F.softmax(logits, dim=1)` normalizes each row so the 3 values sum to 1.0. Now each value is a proper probability. Expand `probs` in the inspector -- each row should sum to 1. The highest probability in each row is the model's predicted class."},
            {"step_range": [8, 9], "title": "Cross-Entropy Loss", "explanation": "`F.cross_entropy` combines softmax and negative log-likelihood in a single, numerically stable operation. It measures how far the predicted distribution is from the true labels. We pass `logits` (not `probs`) to cross_entropy because it applies softmax internally. backward() computes gradients for all parameters."},
        ],
    },
    "foundations-nonlinearity": {
        "title": "Why Non-linearity Matters",
        "description": "Compare a linear-only model vs one with ReLU activation.",
        "category": "getting-started",
        "estimated_minutes": 4,
        "prerequisites": ["foundations-classification"],
        "code": """\
import torch
import torch.nn as nn
linear_only = nn.Sequential(nn.Linear(2, 4), nn.Linear(4, 1))
with_relu = nn.Sequential(nn.Linear(2, 4), nn.ReLU(), nn.Linear(4, 1))
x = torch.tensor([[1.0, 2.0], [-1.0, 0.5], [0.5, -1.0]])
out_linear = linear_only(x)
out_relu = with_relu(x)
vals = torch.linspace(-2, 2, 9)
relu_vals = torch.relu(vals)
""",
        "annotations": [
            {"step_range": [0, 3], "title": "Two Models: Linear vs Non-linear", "explanation": "Both models map 2 inputs to 1 output through a hidden layer of size 4. The key difference: `linear_only` has no activation function, while `with_relu` has ReLU between the linear layers. Without activation, stacking linear layers collapses to a single linear transformation -- the network gains no benefit from depth."},
            {"step_range": [4, 6], "title": "Comparing Outputs", "explanation": "Both models produce different outputs for the same input, but `linear_only` can only represent linear functions (planes in 2D). `with_relu` can represent non-linear functions (curved boundaries, corners). Compare `out_linear` and `out_relu` in the inspector -- different values, but more importantly, different capabilities."},
            {"step_range": [7, 8], "title": "ReLU Visualized", "explanation": "`relu(x) = max(0, x)`: negative values become 0, positive values pass through unchanged. `vals` contains [-2, -1.5, ..., 1.5, 2] and `relu_vals` zeros out all negatives. This simple function is what enables deep networks to learn complex, non-linear patterns. Expand both tensors in the inspector to see the transformation."},
        ],
    },
    "foundations-reproducibility": {
        "title": "Reproducibility & Random Seeds",
        "description": "Use manual_seed to get reproducible results.",
        "category": "getting-started",
        "estimated_minutes": 3,
        "prerequisites": [],
        "code": """\
import torch
a = torch.randn(3)
torch.manual_seed(42)
b = torch.randn(3)
torch.manual_seed(42)
c = torch.randn(3)
are_equal = torch.equal(b, c)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Random Without Seed", "explanation": "`torch.randn` produces different random values every time the program runs. Expand `a` in the Tensor Inspector to see its values -- if you run this tutorial again, `a` will have different numbers. This makes debugging and reproducing results difficult."},
            {"step_range": [2, 3], "title": "Setting a Seed", "explanation": "`torch.manual_seed(42)` initializes the random number generator to a known state. The next call to `randn` will always produce the same values when seeded with 42. Expand `b` in the inspector to see its values -- these will be identical every time you run this code."},
            {"step_range": [4, 6], "title": "Same Seed = Same Values", "explanation": "Setting the seed to 42 again resets the random number generator to the exact same state. `c` gets the same values as `b`, and `are_equal` is True. Use manual_seed at the start of experiments to ensure reproducible results across runs and machines."},
        ],
    },
    # ══════════════════════════════════════════════════════════
    # BATCH 1: TRANSFORMERS
    # ══════════════════════════════════════════════════════════
    "tfm-attention": {
        "title": "Scaled Dot-Product Attention",
        "description": "The core attention mechanism from 'Attention Is All You Need'.",
        "category": "transformers",
        "estimated_minutes": 5,
        "prerequisites": ["foundations-autograd"],
        "code": """\
import torch
import torch.nn.functional as F
import math
d_k = 8
q = torch.randn(1, 4, d_k)
k = torch.randn(1, 4, d_k)
v = torch.randn(1, 4, d_k)
scores = torch.bmm(q, k.transpose(1, 2)) / math.sqrt(d_k)
weights = F.softmax(scores, dim=-1)
output = torch.bmm(weights, v)
""",
        "annotations": [
            {"step_range": [0, 6], "title": "Setup: Query, Key, Value", "explanation": "Attention takes three inputs: Q (what am I looking for?), K (what do I contain?), and V (what do I output?). Each has shape (batch=1, seq_len=4, d_k=8) -- one batch, 4 tokens, each represented as an 8-dimensional vector. In self-attention, Q, K, and V all come from the same input sequence."},
            {"step_range": [7, 7], "title": "Step 1: Compute Scores", "explanation": "Q multiplied by K-transposed measures similarity between every pair of tokens. Dividing by sqrt(d_k) prevents the dot products from growing too large, which would push softmax into regions with tiny gradients. The result has shape (1, 4, 4) -- a 4x4 attention matrix where entry [i,j] is how much token i attends to token j."},
            {"step_range": [8, 8], "title": "Step 2: Softmax to Attention Weights", "explanation": "Softmax normalizes each row to sum to 1.0. Row i shows how much token i attends to every other token. This is the attention pattern you see in Transformer visualizations. Expand `weights` in the inspector -- each row of the 4x4 matrix sums to 1."},
            {"step_range": [9, 9], "title": "Step 3: Weighted Sum of Values", "explanation": "`weights @ V` produces the final output. Each token's output is a weighted combination of ALL value vectors, with weights determined by the attention scores. Shape (1, 4, 8) -- same as input. Tokens with high attention weights contribute more to the output, allowing the model to focus on relevant context."},
        ],
    },
    "tfm-multihead": {
        "title": "Multi-Head Attention",
        "description": "Multiple attention heads in parallel, each learning different relationships.",
        "category": "transformers",
        "estimated_minutes": 5,
        "prerequisites": ["tfm-attention"],
        "code": """\
import torch
import torch.nn as nn
d_model = 16
n_heads = 4
mha = nn.MultiheadAttention(embed_dim=d_model, num_heads=n_heads, batch_first=True)
x = torch.randn(2, 5, d_model)
attn_output, attn_weights = mha(x, x, x)
""",
        "annotations": [
            {"step_range": [0, 4], "title": "Setup", "explanation": "d_model=16 is the embedding dimension, split across n_heads=4, so each head works with d_k = 16/4 = 4 dimensions. Multiple heads let the model attend to different types of relationships simultaneously -- one head might capture syntax, another semantics, another positional patterns."},
            {"step_range": [5, 5], "title": "Input Sequence", "explanation": "x has shape (batch=2, seq_len=5, d_model=16): 2 sequences of 5 tokens each, where each token is a 16-dimensional vector. This is what comes out of an embedding layer. With batch_first=True, the batch dimension comes first."},
            {"step_range": [6, 6], "title": "Self-Attention", "explanation": "We pass x as all three arguments (Q, K, V) -- this is self-attention, where each token attends to all tokens including itself. `attn_output` has the same shape as input (2, 5, 16). `attn_weights` shows the attention pattern -- for each batch, a 5x5 matrix showing how each token attends to every other token. Inspect both outputs to explore the attention patterns."},
        ],
    },
    "tfm-encoder-decoder": {
        "title": "Transformer Encoder & Decoder",
        "description": "Full encoder-decoder transformer: self-attention + cross-attention.",
        "category": "transformers",
        "estimated_minutes": 7,
        "prerequisites": ["tfm-multihead"],
        "code": """\
import torch
import torch.nn as nn
d_model = 16
nhead = 4
encoder_layer = nn.TransformerEncoderLayer(d_model=d_model, nhead=nhead, dim_feedforward=32, batch_first=True)
encoder = nn.TransformerEncoder(encoder_layer, num_layers=2)
decoder_layer = nn.TransformerDecoderLayer(d_model=d_model, nhead=nhead, dim_feedforward=32, batch_first=True)
decoder = nn.TransformerDecoder(decoder_layer, num_layers=2)
src = torch.randn(2, 6, d_model)
tgt = torch.randn(2, 4, d_model)
memory = encoder(src)
output = decoder(tgt, memory)
""",
        "annotations": [
            {"step_range": [0, 7], "title": "Building the Transformer", "explanation": "The encoder has 2 layers, each containing self-attention and a feed-forward network (FFN). The decoder also has 2 layers, each containing self-attention, cross-attention (attending to the encoder output), and an FFN. This is the original Transformer architecture from 'Attention Is All You Need'."},
            {"step_range": [8, 9], "title": "Source and Target", "explanation": "src has shape (2, 6, 16): 2 batches of 6 source tokens. tgt has shape (2, 4, 16): 4 target tokens. Think of this like translation: source is the English sentence (6 words) and target is the French sentence (4 words). Both use 16-dimensional embeddings."},
            {"step_range": [10, 10], "title": "Encoding", "explanation": "The encoder processes the source sequence through 2 layers of self-attention + FFN. Each source token attends to all other source tokens, building contextual representations. The output `memory` has the same shape as src (2, 6, 16) but now each token's representation is enriched with context from the full sequence."},
            {"step_range": [11, 11], "title": "Decoding", "explanation": "The decoder uses two types of attention: (1) masked self-attention on the target (each target token can only attend to earlier tokens), and (2) cross-attention to the encoder output `memory` (target tokens attend to all source tokens). The output has shape (2, 4, 16) -- same as tgt. This is where the model decides what to generate."},
        ],
    },
    "tfm-positional-encoding": {
        "title": "Positional Encoding (Sinusoidal)",
        "description": "How transformers know word order using sin/cos patterns.",
        "category": "transformers",
        "estimated_minutes": 4,
        "prerequisites": ["tfm-attention"],
        "code": """\
import torch
import math
d_model = 16
max_len = 10
pe = torch.zeros(max_len, d_model)
position = torch.arange(0, max_len).unsqueeze(1).float()
div_term = torch.exp(torch.arange(0, d_model, 2).float() * -(math.log(10000.0) / d_model))
pe[:, 0::2] = torch.sin(position * div_term)
pe[:, 1::2] = torch.cos(position * div_term)
tokens = torch.randn(1, max_len, d_model)
encoded = tokens + pe.unsqueeze(0)
""",
        "annotations": [
            {"step_range": [0, 4], "title": "Setup", "explanation": "Transformers process all tokens in parallel, so they have no built-in notion of word order. 'The cat sat' and 'sat cat the' would look identical without position information. We create a (max_len=10, d_model=16) matrix to hold a unique position encoding for each position."},
            {"step_range": [5, 6], "title": "Position and Frequency", "explanation": "`position` is [0, 1, 2, ..., 9] -- the index of each token. `div_term` creates frequencies that decrease exponentially. Low-indexed dimensions oscillate rapidly (capturing fine position differences), while high-indexed dimensions change slowly (capturing coarse position). This multi-scale encoding lets the model attend to both nearby and distant relationships."},
            {"step_range": [7, 8], "title": "Sin and Cos Patterns", "explanation": "Even dimensions use sine, odd dimensions use cosine, each at a different frequency. This gives every position a unique fingerprint. Nearby positions have similar encodings (making it easy to learn relative positions), while distant positions differ significantly. Expand `pe` in the inspector to see the wave patterns."},
            {"step_range": [9, 10], "title": "Adding to Tokens", "explanation": "`tokens + pe` adds position information to the token embeddings. The model can now distinguish 'cat sat' from 'sat cat' because each word's embedding has been shifted by its position-specific encoding. The output `encoded` has the same shape (1, 10, 16) but now carries both semantic and positional information."},
        ],
    },
    # ══════════════════════════════════════════════════════════
    # BATCH 1: GAN + DIFFUSION
    # ══════════════════════════════════════════════════════════
    "gan-original": {
        "title": "Original GAN: Generator vs Discriminator",
        "description": "The adversarial game: one network generates, the other judges.",
        "category": "generative",
        "estimated_minutes": 5,
        "prerequisites": ["foundations-workflow"],
        "code": """\
import torch
import torch.nn as nn
G = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 2), nn.Tanh())
D = nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 1), nn.Sigmoid())
z = torch.randn(8, 4)
fake_data = G(z)
fake_score = D(fake_data)
real_data = torch.randn(8, 2)
real_score = D(real_data)
criterion = nn.BCELoss()
d_loss = criterion(real_score, torch.ones_like(real_score)) + criterion(fake_score, torch.zeros_like(fake_score))
g_loss = criterion(D(G(z)), torch.ones(8, 1))
""",
        "annotations": [
            {"step_range": [0, 3], "title": "Generator & Discriminator", "explanation": "The Generator (G) maps 4D noise to 2D fake data points using Linear(4,8) + ReLU + Linear(8,2) + Tanh. The Discriminator (D) maps 2D data to a probability (0=fake, 1=real) using Linear(2,8) + ReLU + Linear(8,1) + Sigmoid. These two networks compete: G tries to fool D, while D tries to distinguish real from fake."},
            {"step_range": [4, 5], "title": "Generate Fake Data", "explanation": "z is random noise sampled from a standard normal distribution, shape (8, 4) -- a batch of 8 noise vectors. `G(z)` transforms this noise into fake 2D points. Expand `fake_data` in the inspector to see the generated values. Tanh constrains output to [-1, 1]."},
            {"step_range": [6, 8], "title": "Discriminator Scores", "explanation": "D judges both fake and real data. `fake_score` should ideally be near 0 (D detects fakes) and `real_score` near 1 (D recognizes real data). Before training, D has not learned yet so scores will be random. Compare fake_score vs real_score in the inspector."},
            {"step_range": [9, 10], "title": "Discriminator Loss", "explanation": "D wants real data scored as 1 and fake data scored as 0. `d_loss` combines both objectives using binary cross-entropy. Lower d_loss means D is better at telling real from fake. In training, you minimize d_loss first to strengthen D."},
            {"step_range": [11, 11], "title": "Generator Loss", "explanation": "G wants D to score its fake data as 1 (fool the discriminator). `g_loss` measures how well G is fooling D -- lower means G produces more convincing fakes. Training alternates: update D to improve discrimination, then update G to improve deception. This adversarial game drives both networks to improve."},
        ],
    },
    "diff-ddpm": {
        "title": "DDPM: Denoising Diffusion Probabilistic Models",
        "description": "The forward noising process and the training objective for denoising.",
        "category": "generative",
        "estimated_minutes": 7,
        "prerequisites": ["foundations-workflow"],
        "code": """\
import torch
import torch.nn.functional as F
T = 10
beta = torch.linspace(0.0001, 0.02, T)
alpha = 1 - beta
alpha_bar = torch.cumprod(alpha, dim=0)
x0 = torch.randn(4, 2)
t = 5
noise = torch.randn_like(x0)
sqrt_alpha_bar = torch.sqrt(alpha_bar[t])
sqrt_one_minus = torch.sqrt(1 - alpha_bar[t])
xt = sqrt_alpha_bar * x0 + sqrt_one_minus * noise
predicted_noise = torch.randn_like(x0)
loss = F.mse_loss(predicted_noise, noise)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Setup", "explanation": "DDPM (Denoising Diffusion Probabilistic Models) works in two phases: (1) gradually add noise to data until it becomes pure noise (forward process), then (2) learn to reverse this by predicting and removing the noise (reverse process). This tutorial focuses on the forward process and training objective."},
            {"step_range": [2, 5], "title": "Noise Schedule", "explanation": "beta increases linearly from 0.0001 to 0.02 over T=10 steps -- this controls how much noise is added at each step. alpha = 1 - beta. alpha_bar is the cumulative product of all alphas up to step t -- it controls how much original signal remains. At t=0, alpha_bar is near 1 (mostly signal). At t=T, alpha_bar is near 0 (mostly noise). Expand `alpha_bar` in the inspector to see this decay."},
            {"step_range": [6, 8], "title": "Original Data & Random Noise", "explanation": "`x0` is our clean data: 4 samples of 2D points. We pick timestep t=5 (halfway through the schedule) and sample Gaussian noise with the same shape. In a real diffusion model, t is randomly sampled during training so the model learns to denoise at every noise level."},
            {"step_range": [9, 11], "title": "Forward Process: Adding Noise", "explanation": "xt = sqrt(alpha_bar_t) * x0 + sqrt(1 - alpha_bar_t) * noise. This is the closed-form formula for jumping directly to any timestep t. At t=0, xt is nearly x0 (clean). At t=T, xt is nearly pure noise. Compare x0 and xt in the Tensor Inspector to see how much the data has been corrupted at t=5."},
            {"step_range": [12, 13], "title": "Training Objective", "explanation": "The model takes the noisy data xt and tries to predict the noise that was added. MSE between predicted and actual noise is the loss. By learning to predict noise at every timestep, the model can iteratively denoise pure noise back into realistic data during generation. In practice, a UNet does this prediction."},
        ],
    },
    # ══════════════════════════════════════════════════════════
    # BATCH 1: TRAINING TECHNIQUES
    # ══════════════════════════════════════════════════════════
    "train-sgd-adam": {
        "title": "Optimizers: SGD vs Adam",
        "description": "Compare one step of SGD vs Adam on the same problem.",
        "category": "training",
        "estimated_minutes": 5,
        "prerequisites": ["foundations-loss-optim"],
        "code": """\
import torch
import torch.nn as nn
X = torch.randn(16, 2)
y = (X[:, 0] * 2 + X[:, 1]).unsqueeze(1)
model_sgd = nn.Linear(2, 1)
opt_sgd = torch.optim.SGD(model_sgd.parameters(), lr=0.1)
loss_sgd = nn.functional.mse_loss(model_sgd(X), y)
opt_sgd.zero_grad()
loss_sgd.backward()
opt_sgd.step()
after_sgd = nn.functional.mse_loss(model_sgd(X), y)
model_adam = nn.Linear(2, 1)
opt_adam = torch.optim.Adam(model_adam.parameters(), lr=0.01)
loss_adam = nn.functional.mse_loss(model_adam(X), y)
opt_adam.zero_grad()
loss_adam.backward()
opt_adam.step()
after_adam = nn.functional.mse_loss(model_adam(X), y)
""",
        "annotations": [
            {"step_range": [0, 3], "title": "Setup", "explanation": "We define a simple regression problem: y = 2*x1 + x2. The dataset has 16 samples with 2 features each. Both SGD and Adam will try to learn the correct weights [2, 1] starting from random initialization. This controlled setup lets us directly compare optimizer behavior."},
            {"step_range": [4, 10], "title": "SGD: One Training Step", "explanation": "Vanilla Stochastic Gradient Descent: compute loss, compute gradients via backward(), then subtract lr*gradient from each weight. SGD treats all parameters equally with the same learning rate. Compare `loss_sgd` (before the step) with `after_sgd` (after the step) in the inspector to see how much one SGD step reduced the loss."},
            {"step_range": [11, 17], "title": "Adam: One Training Step", "explanation": "Adam maintains running averages of both the gradient (first moment) and the squared gradient (second moment) for each parameter, adapting the effective learning rate individually. This often leads to faster convergence, especially for sparse gradients. Compare `after_adam` with `after_sgd` in the inspector -- Adam typically makes more progress per step due to its adaptive learning rates."},
        ],
    },
    "train-batchnorm": {
        "title": "Batch Normalization",
        "description": "See how BatchNorm normalizes features across the batch dimension.",
        "category": "training",
        "estimated_minutes": 4,
        "prerequisites": ["foundations-workflow"],
        "code": """\
import torch
import torch.nn as nn
bn = nn.BatchNorm1d(4)
x = torch.randn(8, 4) * torch.tensor([1.0, 10.0, 100.0, 0.01])
before_mean = x.mean(dim=0)
before_std = x.std(dim=0)
bn.train()
out = bn(x)
after_mean = out.mean(dim=0)
after_std = out.std(dim=0)
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Setup", "explanation": "`nn.BatchNorm1d(4)` creates a batch normalization layer for 4 features. It learns two parameters per feature: a scale (gamma) and shift (beta), initialized to 1 and 0 respectively. BatchNorm is commonly placed between linear/conv layers and activation functions."},
            {"step_range": [3, 5], "title": "Before: Different Scales", "explanation": "The 4 features have wildly different scales: feature 0 has scale 1x, feature 1 has 10x, feature 2 has 100x, and feature 3 has 0.01x. Expand `before_mean` and `before_std` in the inspector to see these disparate statistics. Networks struggle to learn when inputs have inconsistent scales."},
            {"step_range": [6, 7], "title": "Batch Normalization", "explanation": "`bn(x)` normalizes each feature across the batch dimension to approximately mean=0 and std=1. The formula is: (x - batch_mean) / batch_std * gamma + beta. In training mode, it uses the current batch statistics and updates running averages for inference."},
            {"step_range": [8, 9], "title": "After: Normalized", "explanation": "Expand `after_mean` and `after_std` in the inspector -- mean should be approximately 0 and std approximately 1 for all 4 features, regardless of their original scale. This normalization stabilizes training by ensuring each layer receives inputs with consistent statistics, enabling higher learning rates and faster convergence."},
        ],
    },
    "train-layernorm": {
        "title": "Layer Normalization",
        "description": "LayerNorm normalizes across features (not batch) — used in Transformers.",
        "category": "training",
        "estimated_minutes": 4,
        "prerequisites": ["train-batchnorm"],
        "code": """\
import torch
import torch.nn as nn
ln = nn.LayerNorm(4)
x = torch.tensor([[1.0, 10.0, 100.0, 0.01]])
out = ln(x)
batch = torch.randn(8, 4) * torch.tensor([1.0, 10.0, 100.0, 0.01])
batch_out = ln(batch)
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Setup", "explanation": "`nn.LayerNorm(4)` normalizes across the 4 features WITHIN each sample, not across the batch like BatchNorm. It also learns scale and shift parameters. LayerNorm is the normalization of choice for Transformers because it works identically regardless of batch size."},
            {"step_range": [3, 4], "title": "Single Sample", "explanation": "The input [1, 10, 100, 0.01] has very different feature scales. LayerNorm computes the mean and std across these 4 features for this single sample, then normalizes to mean=0, std=1. Expand `out` in the inspector to see the result -- all values are now on a comparable scale."},
            {"step_range": [5, 6], "title": "Batch Independent", "explanation": "Unlike BatchNorm, LayerNorm normalizes each sample independently. Each row in `batch_out` has mean approximately 0 and std approximately 1, computed using only that row's values. Adding or removing samples from the batch does not affect the normalization of existing samples. This property is essential for Transformers, where sequence lengths and batch sizes vary."},
        ],
    },
    # ══════════════════════════════════════════════════════════
    # BATCH 2: VISION
    # ══════════════════════════════════════════════════════════
    "vision-cnn-basics": {
        "title": "CNN Building Blocks",
        "description": "Convolution, ReLU, pooling, and a linear classifier -- the essential CNN pipeline.",
        "category": "vision",
        "estimated_minutes": 5,
        "prerequisites": ["foundations-workflow"],
        "code": """\
import torch
import torch.nn as nn
images = torch.randn(2, 1, 8, 8)
conv = nn.Conv2d(1, 4, kernel_size=3, padding=1)
conv_out = conv(images)
relu_out = torch.relu(conv_out)
pool = nn.MaxPool2d(2)
pool_out = pool(relu_out)
flat = pool_out.flatten(start_dim=1)
classifier = nn.Linear(flat.shape[1], 3)
logits = classifier(flat)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and the neural network module. `torch.nn` provides all the standard layers used in CNNs."},
            {"step_range": [2, 3], "title": "Images and Convolution Layer", "explanation": "We create a batch of 2 grayscale 8x8 images with shape (2, 1, 8, 8) -- (batch, channels, height, width). The Conv2d layer has 1 input channel, 4 output filters, a 3x3 kernel, and padding=1 to preserve spatial dimensions. Inspect `conv` to see the learnable filters."},
            {"step_range": [4, 5], "title": "Convolution + ReLU", "explanation": "The convolution produces shape (2, 4, 8, 8) -- 4 feature maps for each image. Each filter detects a different pattern. ReLU zeros out negative activations, adding non-linearity. Compare `conv_out` and `relu_out` in the Tensor Inspector -- notice negative values become 0."},
            {"step_range": [6, 7], "title": "Max Pooling", "explanation": "MaxPool2d(2) takes the maximum value in each 2x2 window, halving the spatial dimensions. Shape goes from (2, 4, 8, 8) to (2, 4, 4, 4). This reduces computation and provides translational invariance -- small shifts in the input produce the same pooled output."},
            {"step_range": [8, 10], "title": "Flatten and Classify", "explanation": "Flatten converts the 3D feature maps (4, 4, 4) into a 1D vector of size 64 per sample. The linear classifier maps this to 3 class logits. This is the standard CNN pattern: conv layers extract features, then linear layers classify them. Check the final `logits` shape (2, 3)."},
        ],
    },
    "vision-cnn-classifier": {
        "title": "CNN Classifier with Backward Pass",
        "description": "A complete CNN class with forward pass, cross-entropy loss, and backpropagation.",
        "category": "vision",
        "estimated_minutes": 5,
        "prerequisites": ["vision-cnn-basics"],
        "code": """\
import torch
import torch.nn as nn
class SimpleCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2))
        self.classifier = nn.Sequential(nn.Flatten(), nn.Linear(8*4*4, 3))
    def forward(self, x):
        x = self.features(x)
        return self.classifier(x)
model = SimpleCNN()
x = torch.randn(4, 1, 8, 8)
out = model(x)
loss = nn.functional.cross_entropy(out, torch.tensor([0,1,2,1]))
loss.backward()
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and `torch.nn` to define our CNN as a proper module class."},
            {"step_range": [2, 5], "title": "Defining the CNN Class", "explanation": "SimpleCNN inherits from nn.Module. The `features` block chains Conv2d(1,8,3) -> ReLU -> MaxPool2d(2), extracting spatial features. The `classifier` flattens and maps to 3 classes via a linear layer. Note the input to the linear layer is 8*4*4=128 because pooling halves 8x8 to 4x4 with 8 channels."},
            {"step_range": [6, 8], "title": "Forward Pass", "explanation": "We create a batch of 4 grayscale 8x8 images. `model(x)` runs the forward method: features extract spatial patterns, then the classifier produces 3 logits per image. Inspect `out` in the Tensor Inspector -- shape should be (4, 3)."},
            {"step_range": [9, 10], "title": "Loss and Backpropagation", "explanation": "Cross-entropy loss compares the 3-class logits against integer labels [0,1,2,1]. `loss.backward()` computes gradients for all parameters -- both convolutional filters and linear weights. Check the Computational Graph to see the full chain from input through conv, relu, pool, flatten, linear, to loss."},
        ],
    },
    "vision-resnet": {
        "title": "Residual Connections (ResNet)",
        "description": "Skip connections that let gradients flow through deep networks.",
        "category": "vision",
        "estimated_minutes": 5,
        "prerequisites": ["vision-cnn-basics"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class ResidualBlock(nn.Module):
    def __init__(self, channels):
        super().__init__()
        self.block = nn.Sequential(nn.Linear(channels, channels), nn.ReLU(), nn.Linear(channels, channels))
    def forward(self, x):
        return torch.relu(x + self.block(x))
block = ResidualBlock(8)
x = torch.randn(4, 8)
out = block(x)
stacked = nn.Sequential(ResidualBlock(8), ResidualBlock(8), ResidualBlock(8))
deep_out = stacked(x)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and the neural network module to build our residual block."},
            {"step_range": [2, 3], "title": "ResidualBlock Definition", "explanation": "The key idea: `x + self.block(x)` adds the input directly to the transformed output. The block learns the *residual* (the difference from identity). If the block outputs zeros, the layer simply passes the input through. This makes it easy for deep networks to learn identity mappings, solving the vanishing gradient problem."},
            {"step_range": [4, 6], "title": "Single Block Forward Pass", "explanation": "We create input x with shape (4, 8) and pass it through one ResidualBlock. The output has the same shape (4, 8) because the skip connection requires matching dimensions. Compare `x` and `out` in the Tensor Inspector -- `out` is the input plus a learned transformation, passed through ReLU."},
            {"step_range": [7, 14], "title": "Stacking Residual Blocks", "explanation": "Three ResidualBlocks are chained in sequence. Each block refines the representation while maintaining a direct path for gradients to flow backward. This is why ResNets can be hundreds of layers deep without suffering from vanishing gradients. Compare `deep_out` with `out` -- the deeper network produces a more transformed representation. Check the Computational Graph to see the parallel paths (skip + transform) at each block."},
        ],
    },
    "vision-unet": {
        "title": "U-Net: Encoder-Decoder with Skip Connections",
        "description": "Downsample, process, upsample, and concatenate -- the U-Net architecture for segmentation.",
        "category": "vision",
        "estimated_minutes": 5,
        "prerequisites": ["vision-cnn-basics"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class MiniUNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.enc = nn.Sequential(nn.Conv2d(1, 4, 3, padding=1), nn.ReLU())
        self.down = nn.MaxPool2d(2)
        self.mid = nn.Sequential(nn.Conv2d(4, 8, 3, padding=1), nn.ReLU())
        self.up = nn.Upsample(scale_factor=2)
        self.dec = nn.Sequential(nn.Conv2d(12, 4, 3, padding=1), nn.ReLU(), nn.Conv2d(4, 1, 1))
    def forward(self, x):
        e = self.enc(x)
        m = self.mid(self.down(e))
        u = self.up(m)
        return self.dec(torch.cat([u, e], dim=1))
model = MiniUNet()
x = torch.randn(1, 1, 8, 8)
out = model(x)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules to build a miniature U-Net."},
            {"step_range": [2, 7], "title": "U-Net Architecture", "explanation": "The U-Net has a symmetric encoder-decoder structure. The encoder (enc) extracts features, downsampling halves spatial dimensions (8x8 -> 4x4). The middle layer (mid) processes at the lowest resolution with more channels. The decoder upsamples back (4x4 -> 8x8) and the decoder conv expects 12 input channels: 8 from upsampled + 4 from the skip connection."},
            {"step_range": [8, 9], "title": "Input Image", "explanation": "We create a single grayscale 8x8 image with shape (1, 1, 8, 8). In practice, U-Nets are used for segmentation tasks where the output has the same spatial dimensions as the input -- each pixel gets a class label."},
            {"step_range": [10, 13], "title": "U-Net Forward Pass", "explanation": "The data flows in a U shape: encode (1,1,8,8)->(1,4,8,8), downsample (1,4,4,4), middle (1,8,4,4), upsample (1,8,8,8), concatenate with encoder features (1,12,8,8), decode (1,1,8,8). The skip connection (torch.cat) preserves fine spatial details lost during downsampling. Check the output shape -- it matches the input spatial dimensions. This is essential for pixel-level predictions."},
        ],
    },
    "vision-convmixer": {
        "title": "ConvMixer: Patches Meet Convolutions",
        "description": "Patch embedding followed by depthwise-separable convolution mixing.",
        "category": "vision",
        "estimated_minutes": 5,
        "prerequisites": ["vision-cnn-basics"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class ConvMixerBlock(nn.Module):
    def __init__(self, dim):
        super().__init__()
        self.depthwise = nn.Conv2d(dim, dim, 3, padding=1, groups=dim)
        self.pointwise = nn.Conv2d(dim, dim, 1)
    def forward(self, x):
        return self.pointwise(torch.relu(x + self.depthwise(x)))
patch_embed = nn.Conv2d(1, 8, kernel_size=4, stride=4)
x = torch.randn(2, 1, 8, 8)
patches = torch.relu(patch_embed(x))
mixer = ConvMixerBlock(8)
out = mixer(patches)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules to build the ConvMixer architecture."},
            {"step_range": [2, 4], "title": "Patch Embedding", "explanation": "The patch embedding uses a Conv2d with kernel_size=4 and stride=4 to split the 8x8 image into non-overlapping 4x4 patches, producing a 2x2 spatial grid with 8 channels. This is similar to how Vision Transformers tokenize images. Inspect `patches` -- shape should be (2, 8, 2, 2)."},
            {"step_range": [5, 8], "title": "ConvMixer Block", "explanation": "The block uses depthwise-separable convolutions: the depthwise conv (groups=dim) processes each channel independently for spatial mixing, while the pointwise conv (1x1) mixes information across channels. The residual connection (x + depthwise(x)) adds a skip path. This is computationally efficient compared to standard convolutions."},
            {"step_range": [9, 9], "title": "Mixed Output", "explanation": "The mixer processes the patches, maintaining the same shape. The depthwise conv captures spatial relationships within each channel, and the pointwise conv combines channel information. Inspect `out` in the Tensor Inspector -- same shape as patches but with mixed spatial and channel information."},
        ],
    },
    "vision-vit": {
        "title": "Vision Transformer (ViT)",
        "description": "Patch embedding, CLS token, positional encoding, and transformer encoder for image classification.",
        "category": "vision",
        "estimated_minutes": 7,
        "prerequisites": ["vision-cnn-basics", "tfm-multihead"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
x = torch.randn(2, 1, 8, 8)
patch_embed = nn.Conv2d(1, 16, kernel_size=4, stride=4)
patches = patch_embed(x).flatten(2).transpose(1, 2)
cls_token = nn.Parameter(torch.randn(1, 1, 16))
tokens = torch.cat([cls_token.expand(2, -1, -1), patches], dim=1)
pos_embed = nn.Parameter(torch.randn(1, tokens.shape[1], 16))
tokens = tokens + pos_embed
encoder = nn.TransformerEncoderLayer(d_model=16, nhead=4, dim_feedforward=32, batch_first=True)
encoded = encoder(tokens)
cls_out = encoded[:, 0]
logits = nn.Linear(16, 3)(cls_out)
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Image Input", "explanation": "We start with a batch of 2 grayscale 8x8 images. ViT treats images as sequences of patches, just like NLP transformers treat text as sequences of tokens."},
            {"step_range": [3, 4], "title": "Patch Embedding", "explanation": "Conv2d with kernel=4, stride=4 splits each 8x8 image into non-overlapping 4x4 patches, producing 2x2=4 patches per image. `.flatten(2).transpose(1,2)` reshapes from (2, 16, 2, 2) to (2, 4, 16) -- a sequence of 4 patch tokens, each with embedding dimension 16. Inspect `patches` to verify this shape."},
            {"step_range": [5, 8], "title": "CLS Token and Positional Encoding", "explanation": "A learnable CLS token is prepended to each sequence, making it 5 tokens long. Positional embeddings are added so the transformer knows which patch came from where. Without position information, the model could not distinguish spatial arrangements. Check `tokens` shape: (2, 5, 16)."},
            {"step_range": [9, 10], "title": "Transformer Encoding", "explanation": "The transformer encoder applies self-attention across all 5 tokens (CLS + 4 patches). Each patch attends to every other patch and the CLS token, building global image understanding. The output has the same shape (2, 5, 16)."},
            {"step_range": [11, 12], "title": "Classification from CLS Token", "explanation": "We extract only the CLS token output `encoded[:, 0]` with shape (2, 16) -- it has aggregated information from all patches via attention. A linear layer maps this to 3 class logits. This is the standard ViT classification approach: use the CLS token as a global image representation."},
        ],
    },
    "vision-mlp-mixer": {
        "title": "MLP-Mixer: Token and Channel Mixing",
        "description": "An all-MLP architecture that mixes spatial tokens and channel features separately.",
        "category": "vision",
        "estimated_minutes": 5,
        "prerequisites": ["vision-cnn-basics"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class MixerBlock(nn.Module):
    def __init__(self, num_patches, dim):
        super().__init__()
        self.norm1 = nn.LayerNorm(dim)
        self.token_mix = nn.Linear(num_patches, num_patches)
        self.norm2 = nn.LayerNorm(dim)
        self.channel_mix = nn.Sequential(nn.Linear(dim, dim*2), nn.GELU(), nn.Linear(dim*2, dim))
    def forward(self, x):
        x = x + self.token_mix(self.norm1(x).transpose(1,2)).transpose(1,2)
        return x + self.channel_mix(self.norm2(x))
patches = torch.randn(2, 4, 16)
mixer = MixerBlock(num_patches=4, dim=16)
out = mixer(patches)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules to build the MLP-Mixer block."},
            {"step_range": [2, 2], "title": "Patch Input", "explanation": "Input `patches` has shape (2, 4, 16): 2 batches of 4 spatial patches, each with 16 features. In a full MLP-Mixer, these come from a patch embedding layer applied to an image."},
            {"step_range": [3, 8], "title": "MixerBlock Architecture", "explanation": "The block has two mixing stages: (1) Token mixing applies a linear layer across the spatial dimension (transposing to mix patches), allowing each feature to see all spatial locations. (2) Channel mixing applies an MLP across features at each spatial location. Both have residual connections and layer normalization."},
            {"step_range": [9, 10], "title": "Forward Pass", "explanation": "Token mixing transposes (2,4,16) to (2,16,4), applies Linear(4,4), then transposes back -- this mixes information across patches. Channel mixing applies a 2-layer MLP (16->32->16) at each patch position. The output has the same shape (2, 4, 16). Unlike transformers, MLP-Mixer uses no attention -- just MLPs with transpositions. Inspect `out` to verify the shape."},
        ],
    },
    "vision-transfer": {
        "title": "Transfer Learning: Freeze and Fine-tune",
        "description": "Freeze a pretrained backbone and train only a new classification head.",
        "category": "vision",
        "estimated_minutes": 5,
        "prerequisites": ["vision-cnn-classifier"],
        "code": """\
import torch
import torch.nn as nn
backbone = nn.Sequential(nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Conv2d(8, 16, 3, padding=1), nn.ReLU(), nn.AdaptiveAvgPool2d(1), nn.Flatten())
for p in backbone.parameters():
    p.requires_grad = False
head = nn.Linear(16, 5)
model = nn.Sequential(backbone, head)
x = torch.randn(4, 1, 8, 8)
out = model(x)
loss = nn.functional.cross_entropy(out, torch.tensor([0,1,2,3]))
loss.backward()
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Pretrained Backbone", "explanation": "The backbone is a CNN feature extractor: Conv2d(1,8) -> ReLU -> MaxPool -> Conv2d(8,16) -> ReLU -> AdaptiveAvgPool -> Flatten. AdaptiveAvgPool2d(1) reduces any spatial size to 1x1, producing a 16-dimensional feature vector per image. In practice, this would be a ResNet or similar pretrained on ImageNet."},
            {"step_range": [3, 7], "title": "Freezing the Backbone", "explanation": "Setting `requires_grad = False` on all backbone parameters prevents gradient computation for those weights during backward(). Only the new classification head will be trained. This is transfer learning: reuse learned features and only train the final layer for your task. Inspect `head` -- it maps 16 features to 5 classes."},
            {"step_range": [8, 11], "title": "Forward Pass", "explanation": "Images flow through the frozen backbone (no gradient tracking) and then through the trainable head. The backbone extracts features, the head classifies. Check `out` shape: (4, 5) -- 4 images, 5 class logits."},
            {"step_range": [12, 13], "title": "Backward: Only Head Gets Gradients", "explanation": "After `loss.backward()`, only the head's parameters have gradients. The backbone parameters remain untouched. This dramatically reduces training time and memory, and prevents overfitting when your dataset is small. In the Computational Graph, notice gradients flow through the head but stop at the frozen backbone boundary."},
        ],
    },
    "vision-custom-data": {
        "title": "Custom Dataset and DataLoader",
        "description": "Create a custom Dataset class, sample individual items, and iterate with a DataLoader.",
        "category": "vision",
        "estimated_minutes": 5,
        "prerequisites": ["foundations-workflow"],
        "code": """\
import torch
from torch.utils.data import Dataset, DataLoader
class SimpleDataset(Dataset):
    def __init__(self, n=20):
        self.X = torch.randn(n, 3)
        self.y = (self.X.sum(dim=1) > 0).long()
    def __len__(self):
        return len(self.X)
    def __getitem__(self, idx):
        return self.X[idx], self.y[idx]
ds = SimpleDataset(20)
sample_x, sample_y = ds[0]
loader = DataLoader(ds, batch_size=8, shuffle=True)
batch_x, batch_y = next(iter(loader))
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import `Dataset` and `DataLoader` from `torch.utils.data`. Dataset defines how to access individual samples, while DataLoader handles batching, shuffling, and parallel loading."},
            {"step_range": [2, 3], "title": "Custom Dataset Class", "explanation": "SimpleDataset generates 20 samples with 3 features each. Labels are binary: 1 if the sum of features is positive, 0 otherwise. Every custom Dataset must implement `__len__` (number of samples) and `__getitem__` (return one sample by index). This pattern works for any data source: files, databases, APIs."},
            {"step_range": [4, 5], "title": "Accessing Samples", "explanation": "After creating the dataset with 20 samples, `ds[0]` calls `__getitem__(0)` and returns a (features, label) tuple. Inspect `sample_x` (shape [3]) and `sample_y` (scalar 0 or 1) in the Tensor Inspector. This is how the DataLoader accesses data internally."},
            {"step_range": [6, 7], "title": "DataLoader: Batching and Shuffling", "explanation": "DataLoader wraps the dataset to produce batches. With batch_size=8 and shuffle=True, it randomly selects 8 samples per batch. `batch_x` has shape (8, 3) and `batch_y` has shape (8,). In training loops, you iterate over the loader to get shuffled mini-batches. This is the standard PyTorch data pipeline."},
        ],
    },
    # ══════════════════════════════════════════════════════════
    # BATCH 2: SEQUENCES
    # ══════════════════════════════════════════════════════════
    "seq-rnn-basics": {
        "title": "RNN Basics",
        "description": "A simple recurrent neural network processing a sequence step by step.",
        "category": "sequences",
        "estimated_minutes": 5,
        "prerequisites": ["foundations-workflow"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
rnn = nn.RNN(input_size=4, hidden_size=8, batch_first=True)
x = torch.randn(2, 5, 4)
h0 = torch.zeros(1, 2, 8)
output, h_n = rnn(x, h0)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and the neural network module to build an RNN."},
            {"step_range": [2, 2], "title": "RNN Layer", "explanation": "nn.RNN takes input_size=4 (features per timestep) and hidden_size=8 (internal state dimension). At each timestep, it computes h_t = tanh(W_ih * x_t + W_hh * h_{t-1} + b), combining the current input with the previous hidden state. This recurrence is what gives RNNs memory of past inputs."},
            {"step_range": [3, 4], "title": "Input Sequence and Initial State", "explanation": "x has shape (2, 5, 4): 2 sequences of 5 timesteps with 4 features each. h0 is the initial hidden state, initialized to zeros with shape (1, 2, 8) -- (num_layers, batch, hidden_size). The zero initialization means the RNN starts with no prior context."},
            {"step_range": [5, 5], "title": "RNN Forward Pass", "explanation": "`output` contains hidden states at ALL timesteps, shape (2, 5, 8). `h_n` is the FINAL hidden state, shape (1, 2, 8). Inspect `output` -- each of the 5 timestep outputs incorporates information from all previous timesteps. `h_n` equals `output[:, -1, :]` and is commonly used for classification tasks."},
        ],
    },
    "seq-lstm": {
        "title": "LSTM: Long Short-Term Memory",
        "description": "LSTMs use gates to selectively remember and forget, solving the vanishing gradient problem.",
        "category": "sequences",
        "estimated_minutes": 5,
        "prerequisites": ["seq-rnn-basics"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
lstm = nn.LSTM(input_size=4, hidden_size=8, batch_first=True)
x = torch.randn(2, 5, 4)
h0 = torch.zeros(1, 2, 8)
c0 = torch.zeros(1, 2, 8)
output, (h_n, c_n) = lstm(x, (h0, c0))
last_hidden = h_n.squeeze(0)
logits = nn.Linear(8, 3)(last_hidden)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and the neural network module to build an LSTM."},
            {"step_range": [2, 5], "title": "LSTM Setup", "explanation": "Unlike a basic RNN, LSTM has TWO state vectors: h0 (hidden state) and c0 (cell state). The cell state is a highway for information to flow across timesteps without being squashed by activation functions. Both are initialized to zeros with shape (1, 2, 8). Input x has shape (2, 5, 4): 2 sequences of 5 timesteps."},
            {"step_range": [6, 6], "title": "LSTM Forward Pass", "explanation": "The LSTM processes all 5 timesteps, using forget/input/output gates to control information flow. `output` has shape (2, 5, 8) -- all hidden states. `h_n` and `c_n` are the final hidden and cell states. The cell state c_n carries long-range memory that can persist across many timesteps without degradation."},
            {"step_range": [7, 8], "title": "Classification from Final Hidden", "explanation": "`h_n.squeeze(0)` extracts the final hidden state with shape (2, 8) -- one 8-dimensional vector per sequence. A linear layer maps this to 3 class logits. This is the standard pattern for sequence classification: encode the entire sequence into the final hidden state, then classify."},
        ],
    },
    "seq-highway": {
        "title": "Highway Networks",
        "description": "Gated residual connections that learn how much to transform vs. pass through.",
        "category": "sequences",
        "estimated_minutes": 5,
        "prerequisites": ["seq-lstm"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class HighwayBlock(nn.Module):
    def __init__(self, dim):
        super().__init__()
        self.transform = nn.Linear(dim, dim)
        self.gate = nn.Linear(dim, dim)
    def forward(self, x):
        t = torch.sigmoid(self.gate(x))
        h = torch.relu(self.transform(x))
        return t * h + (1 - t) * x
x = torch.randn(4, 8)
hw = HighwayBlock(8)
out = hw(x)
stacked = nn.Sequential(HighwayBlock(8), HighwayBlock(8))
deep_out = stacked(x)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and the neural network module to build a highway network."},
            {"step_range": [2, 8], "title": "HighwayBlock Architecture", "explanation": "A highway block learns a gate t = sigmoid(gate(x)) that controls how much to transform the input. When t is close to 1, the output is the transformed version h = relu(transform(x)). When t is close to 0, the input passes through unchanged. The formula `t * h + (1-t) * x` smoothly interpolates between transformation and identity. This is similar to LSTM gates applied to feed-forward networks."},
            {"step_range": [9, 11], "title": "Single Block Forward", "explanation": "Input x has shape (4, 8). The highway block produces output of the same shape. Inspect `out` and compare with `x` -- the gate determines how much each feature dimension was transformed. Some dimensions may pass through almost unchanged while others are heavily transformed."},
            {"step_range": [12, 14], "title": "Stacked Highway Blocks", "explanation": "Two highway blocks are stacked sequentially. Each block independently decides how much to transform its input. This allows very deep networks where information can flow unimpeded through gates set near zero. Compare `deep_out` with `out` in the Tensor Inspector to see additional processing. Check the Computational Graph to see the gating mechanism at each layer."},
        ],
    },
    "seq-hyperlstm": {
        "title": "HyperNetworks: Dynamic Weight Generation",
        "description": "A small network generates scaling factors for a larger network's weights.",
        "category": "sequences",
        "estimated_minutes": 7,
        "prerequisites": ["seq-lstm"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class HyperNet(nn.Module):
    def __init__(self, input_dim, hidden_dim, hyper_dim):
        super().__init__()
        self.hyper = nn.Linear(input_dim, hyper_dim)
        self.to_weight = nn.Linear(hyper_dim, hidden_dim)
        self.main = nn.Linear(input_dim, hidden_dim)
    def forward(self, x):
        hz = torch.relu(self.hyper(x))
        scale = torch.sigmoid(self.to_weight(hz))
        return self.main(x) * scale
net = HyperNet(4, 8, 4)
x = torch.randn(3, 4)
out = net(x)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and the neural network module to build a hypernetwork."},
            {"step_range": [2, 7], "title": "HyperNetwork Architecture", "explanation": "The HyperNet has two paths: a main linear layer (input_dim -> hidden_dim) that processes the input, and a hyper network (input_dim -> hyper_dim -> hidden_dim) that generates input-dependent scaling factors. The hyper path uses ReLU for intermediate features and sigmoid to produce scales in [0, 1]. This makes the effective weights dynamic -- they change based on the input."},
            {"step_range": [8, 8], "title": "Forward: Dynamic Scaling", "explanation": "For each input, the hyper network produces a scale vector via sigmoid. The main network's output is element-wise multiplied by this scale. Different inputs produce different scales, so the network effectively uses different weights for different inputs. This is the core idea of hypernetworks -- one network modulates another."},
            {"step_range": [9, 10], "title": "Running the HyperNet", "explanation": "Input x has shape (3, 4) and output has shape (3, 8). Each of the 3 samples gets its own scaling factors from the hyper path. Inspect `out` in the Tensor Inspector -- the values reflect both the main transformation and the input-dependent gating. Check the Computational Graph to see the two parallel paths merging via multiplication."},
        ],
    },
    # ══════════════════════════════════════════════════════════
    # BATCH 2: TRANSFORMERS (continued)
    # ══════════════════════════════════════════════════════════
    "tfm-rope": {
        "title": "Rotary Position Embedding (RoPE)",
        "description": "Encode position by rotating query/key vectors -- used in LLaMA and modern LLMs.",
        "category": "transformers",
        "estimated_minutes": 5,
        "prerequisites": ["tfm-positional-encoding"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
import math
def apply_rope(x, dim):
    seq_len = x.shape[1]
    pos = torch.arange(seq_len).float().unsqueeze(1)
    freqs = 1.0 / (10000 ** (torch.arange(0, dim, 2).float() / dim))
    angles = pos * freqs
    cos_vals = torch.cos(angles).unsqueeze(0)
    sin_vals = torch.sin(angles).unsqueeze(0)
    x1, x2 = x[..., ::2], x[..., 1::2]
    rotated = torch.stack([x1*cos_vals - x2*sin_vals, x1*sin_vals + x2*cos_vals], dim=-1)
    return rotated.flatten(-2)
x = torch.randn(1, 6, 8)
rotated = apply_rope(x, 8)
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Imports", "explanation": "We import PyTorch, neural network modules, and math for the RoPE implementation."},
            {"step_range": [3, 7], "title": "Computing Rotation Frequencies", "explanation": "RoPE encodes position by rotating pairs of dimensions. `freqs` creates exponentially decreasing frequencies (like sinusoidal PE). `angles = pos * freqs` computes rotation angles for each position and frequency pair. The cos and sin values are the rotation matrix components. Higher dimensions rotate more slowly, capturing longer-range positional relationships."},
            {"step_range": [8, 10], "title": "Applying Rotations", "explanation": "Input dimensions are split into pairs (even/odd). Each pair is rotated by the position-specific angle using the 2D rotation formula: [x1*cos - x2*sin, x1*sin + x2*cos]. The key insight: when computing dot products between rotated Q and K vectors, the result depends on their *relative* position, not absolute. This gives RoPE natural relative position encoding."},
            {"step_range": [11, 12], "title": "RoPE in Action", "explanation": "Input x has shape (1, 6, 8). The rotated output has the same shape but each position's vector has been rotated differently. Nearby positions have similar rotations (high dot product), distant positions have different rotations (lower dot product). Compare `x` and `rotated` in the Tensor Inspector -- the values change but norms are preserved because rotation is norm-preserving."},
        ],
    },
    "tfm-alibi": {
        "title": "ALiBi: Attention with Linear Biases",
        "description": "Replace positional embeddings with a simple distance-based bias in attention scores.",
        "category": "transformers",
        "estimated_minutes": 5,
        "prerequisites": ["tfm-positional-encoding"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn.functional as F
import math
def get_alibi_bias(n_heads, seq_len):
    slopes = 2.0 ** (-8.0 * torch.arange(1, n_heads+1).float() / n_heads)
    positions = torch.arange(seq_len).float()
    bias = positions.unsqueeze(0) - positions.unsqueeze(1)
    return slopes.unsqueeze(1).unsqueeze(2) * bias.unsqueeze(0)
n_heads, seq_len, d_k = 4, 6, 8
alibi = get_alibi_bias(n_heads, seq_len)
q = torch.randn(n_heads, seq_len, d_k)
k = torch.randn(n_heads, seq_len, d_k)
scores = torch.bmm(q, k.transpose(1,2)) / math.sqrt(d_k) + alibi
weights = F.softmax(scores, dim=-1)
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Imports", "explanation": "We import PyTorch, functional operations, and math for the ALiBi implementation."},
            {"step_range": [3, 6], "title": "Computing ALiBi Biases", "explanation": "ALiBi adds a linear bias to attention scores based on token distance. Each head gets a different slope (powers of 2), so heads attend at different distance scales. The bias matrix is (positions_i - positions_j) * slope -- nearby tokens get small biases, distant tokens get large negative biases that push attention weights toward zero. Inspect `alibi` to see the distance-dependent bias patterns."},
            {"step_range": [7, 9], "title": "Setup Queries and Keys", "explanation": "We create query and key tensors for 4 heads, 6 tokens, 8 dimensions. Unlike sinusoidal PE or RoPE, ALiBi does not modify the Q/K vectors themselves -- it only adds a bias to the attention scores after the dot product."},
            {"step_range": [10, 11], "title": "Attention with ALiBi", "explanation": "Standard scaled dot-product attention scores are computed, then ALiBi biases are added. The negative biases for distant tokens reduce their attention weights after softmax, creating a natural locality bias. Different heads have different slopes, so some heads attend locally while others attend more broadly. Check `weights` in the inspector -- rows should show higher weights near the diagonal."},
        ],
    },
    "tfm-ffn": {
        "title": "Transformer Feed-Forward Network",
        "description": "The position-wise FFN: expand, activate, contract -- applied independently to each token.",
        "category": "transformers",
        "estimated_minutes": 3,
        "prerequisites": ["tfm-attention"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class FFN(nn.Module):
    def __init__(self, d_model, d_ff):
        super().__init__()
        self.w1 = nn.Linear(d_model, d_ff)
        self.w2 = nn.Linear(d_ff, d_model)
        self.relu = nn.ReLU()
    def forward(self, x):
        return self.w2(self.relu(self.w1(x)))
ffn = FFN(d_model=16, d_ff=64)
x = torch.randn(2, 5, 16)
out = ffn(x)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules to build the transformer FFN."},
            {"step_range": [2, 6], "title": "FFN Architecture", "explanation": "The FFN has two linear layers with ReLU in between. w1 expands from d_model=16 to d_ff=64 (4x expansion), and w2 contracts back to d_model=16. This expand-activate-contract pattern allows the network to process information in a higher-dimensional space. The FFN is applied independently to each token position."},
            {"step_range": [7, 8], "title": "Forward Pass", "explanation": "Input x has shape (2, 5, 16): 2 batches of 5 tokens. The FFN transforms each token independently: 16 -> 64 -> ReLU -> 16. Output shape is the same (2, 5, 16). In a full transformer, the FFN follows the attention layer and is responsible for much of the model's computational capacity. Inspect `out` to verify the shape and compare statistics with `x`."},
        ],
    },
    "tfm-gpt": {
        "title": "GPT: Causal Language Model",
        "description": "Transformer with causal masking -- each token can only attend to previous tokens.",
        "category": "transformers",
        "estimated_minutes": 7,
        "prerequisites": ["tfm-encoder-decoder"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
d_model, nhead = 16, 4
layer = nn.TransformerEncoderLayer(d_model=d_model, nhead=nhead, dim_feedforward=32, batch_first=True)
tokens = torch.randn(2, 8, d_model)
seq_len = tokens.shape[1]
causal_mask = torch.triu(torch.ones(seq_len, seq_len), diagonal=1).bool()
output = layer(tokens, src_mask=causal_mask)
logits = nn.Linear(d_model, 100)(output)
next_token_logits = logits[:, -1, :]
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules to build a GPT-style causal language model."},
            {"step_range": [2, 4], "title": "Transformer Layer and Input", "explanation": "We create a single transformer encoder layer with d_model=16 and 4 attention heads. The input `tokens` has shape (2, 8, 16): 2 sequences of 8 tokens. In a real GPT, these would come from a token embedding + positional encoding."},
            {"step_range": [5, 6], "title": "Causal Mask", "explanation": "`torch.triu` creates an upper triangular matrix of ones. When used as an attention mask, it prevents each token from attending to future tokens. Token 0 can only see itself, token 1 can see tokens 0-1, token 7 can see all 8 tokens. This is what makes GPT autoregressive -- it generates one token at a time, left to right."},
            {"step_range": [7, 9], "title": "Generation: Next Token Prediction", "explanation": "The masked transformer produces contextualized representations. A linear layer maps each to 100 vocabulary logits. `logits[:, -1, :]` extracts predictions for the NEXT token after the sequence -- this is how GPT generates text. The shape is (2, 100): for each of the 2 sequences, a probability distribution over 100 possible next tokens."},
        ],
    },
    "tfm-xl": {
        "title": "Transformer-XL: Segment-Level Recurrence",
        "description": "Process long sequences by caching and reusing hidden states from previous segments.",
        "category": "transformers",
        "estimated_minutes": 7,
        "prerequisites": ["tfm-encoder-decoder"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
d_model, nhead = 16, 4
layer = nn.TransformerEncoderLayer(d_model=d_model, nhead=nhead, dim_feedforward=32, batch_first=True)
seg1 = torch.randn(1, 6, d_model)
out1 = layer(seg1)
memory = out1.detach()
seg2 = torch.randn(1, 6, d_model)
extended = torch.cat([memory, seg2], dim=1)
out2 = layer(extended)
current_out = out2[:, 6:, :]
""",
        "annotations": [
            {"step_range": [0, 3], "title": "Setup", "explanation": "We create a transformer encoder layer with d_model=16 and 4 heads. Transformer-XL extends the context window by caching hidden states from previous segments, allowing attention across segment boundaries."},
            {"step_range": [4, 5], "title": "Process First Segment", "explanation": "Segment 1 has 6 tokens. We process it normally through the transformer layer. The output is detached (no gradient flow to segment 1) and saved as `memory`. In a real Transformer-XL, this memory would be cached for the next segment."},
            {"step_range": [6, 8], "title": "Extended Context for Segment 2", "explanation": "Segment 2 (6 new tokens) is concatenated with the memory from segment 1, creating an extended sequence of 12 tokens. The transformer processes this extended input, allowing segment 2 tokens to attend to segment 1's representations. Inspect `extended` -- shape is (1, 12, 16)."},
            {"step_range": [9, 10], "title": "Extract Current Output", "explanation": "`out2[:, 6:, :]` extracts only the output for the current segment (last 6 tokens). These representations benefit from attending to the cached memory. This sliding window approach lets Transformer-XL process sequences much longer than its maximum attention span. Compare `current_out` shape (1, 6, 16) with the full output shape."},
        ],
    },
    "tfm-switch": {
        "title": "Switch Transformer: Mixture of Experts",
        "description": "Route each token to a single expert FFN via a learned gating network.",
        "category": "transformers",
        "estimated_minutes": 7,
        "prerequisites": ["tfm-encoder-decoder"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
import torch.nn.functional as F
class SwitchFFN(nn.Module):
    def __init__(self, d_model, d_ff, n_experts):
        super().__init__()
        self.gate = nn.Linear(d_model, n_experts)
        self.experts = nn.ModuleList([nn.Sequential(nn.Linear(d_model, d_ff), nn.ReLU(), nn.Linear(d_ff, d_model)) for _ in range(n_experts)])
    def forward(self, x):
        gate_scores = F.softmax(self.gate(x), dim=-1)
        top_expert = gate_scores.argmax(dim=-1)
        output = torch.zeros_like(x)
        for i, expert in enumerate(self.experts):
            mask = (top_expert == i)
            if mask.any():
                output[mask] = expert(x[mask])
        return output
switch = SwitchFFN(d_model=8, d_ff=16, n_experts=4)
x = torch.randn(2, 4, 8)
out = switch(x)
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Imports", "explanation": "We import PyTorch, neural network modules, and functional operations for the Switch Transformer."},
            {"step_range": [3, 8], "title": "Switch FFN Architecture", "explanation": "The SwitchFFN has a gating network and 4 expert FFNs. The gate is a linear layer that scores each expert for each token. Each expert is a standard FFN (Linear -> ReLU -> Linear). Unlike standard transformers where every token goes through the same FFN, here each token is routed to its best expert. This allows massive model capacity with constant compute per token."},
            {"step_range": [9, 15], "title": "Routing and Expert Processing", "explanation": "In the forward pass: (1) gate_scores determine which expert each token prefers, (2) argmax selects the top expert, (3) a loop sends each token to its assigned expert. Only one expert processes each token. Inspect `gate_scores` to see the routing probabilities and `top_expert` to see which expert was selected for each token."},
            {"step_range": [16, 17], "title": "Switch FFN Output", "explanation": "Input x has shape (2, 4, 8): 2 batches of 4 tokens. Each of the 8 tokens was routed to one of 4 experts. The output has the same shape (2, 4, 8). In large models like GShard, this allows trillion-parameter models where each token only activates a fraction of the parameters. Check the Computational Graph for the gating and expert paths."},
        ],
    },
    "tfm-fnet": {
        "title": "FNet: Fourier Transform Instead of Attention",
        "description": "Replace self-attention with a 2D Fourier transform for fast token mixing.",
        "category": "transformers",
        "estimated_minutes": 5,
        "prerequisites": ["tfm-attention"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class FNetBlock(nn.Module):
    def __init__(self, d_model):
        super().__init__()
        self.ffn = nn.Sequential(nn.Linear(d_model, d_model*2), nn.GELU(), nn.Linear(d_model*2, d_model))
        self.norm1 = nn.LayerNorm(d_model)
        self.norm2 = nn.LayerNorm(d_model)
    def forward(self, x):
        fourier = torch.fft.fft2(x).real
        x = self.norm1(x + fourier)
        return self.norm2(x + self.ffn(x))
block = FNetBlock(d_model=8)
x = torch.randn(2, 6, 8)
out = block(x)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules to build the FNet block."},
            {"step_range": [2, 7], "title": "FNet Block Architecture", "explanation": "FNet replaces self-attention with a 2D Fourier transform. The FFT mixes information across both sequence and feature dimensions in O(n log n) time, compared to O(n^2) for attention. The block includes layer normalization, residual connections, and a standard FFN -- only the attention is replaced."},
            {"step_range": [8, 8], "title": "Fourier Mixing", "explanation": "`torch.fft.fft2(x).real` applies a 2D FFT and takes the real part. This globally mixes all tokens with all other tokens and all features with all other features simultaneously. Unlike attention, there are no learnable parameters in this mixing -- it is a fixed mathematical transform. The residual connection and layer norm follow."},
            {"step_range": [9, 10], "title": "FNet Output", "explanation": "Input (2, 6, 8) is processed through Fourier mixing + FFN. The output has the same shape. FNet achieves 92% of BERT's accuracy on many benchmarks while being significantly faster on longer sequences. Inspect `out` in the Tensor Inspector to see the processed representations."},
        ],
    },
    "tfm-aft": {
        "title": "Attention Free Transformer (AFT)",
        "description": "Replace dot-product attention with element-wise operations and learned position biases.",
        "category": "transformers",
        "estimated_minutes": 5,
        "prerequisites": ["tfm-attention"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class AFTSimple(nn.Module):
    def __init__(self, d_model, seq_len):
        super().__init__()
        self.wq = nn.Linear(d_model, d_model)
        self.wk = nn.Linear(d_model, d_model)
        self.wv = nn.Linear(d_model, d_model)
        self.pos_bias = nn.Parameter(torch.randn(seq_len, seq_len))
    def forward(self, x):
        q = torch.sigmoid(self.wq(x))
        k = self.wk(x)
        v = self.wv(x)
        weights = torch.softmax(self.pos_bias, dim=-1)
        kv = weights @ (torch.exp(k) * v)
        return q * kv
aft = AFTSimple(d_model=8, seq_len=4)
x = torch.randn(2, 4, 8)
out = aft(x)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules to build the Attention Free Transformer."},
            {"step_range": [2, 7], "title": "AFT Architecture", "explanation": "AFT has Q, K, V projections like standard attention, but also a learnable position bias matrix (seq_len x seq_len). Instead of computing pairwise dot products between Q and K, AFT uses element-wise multiplication and a fixed position-dependent weighting. The pos_bias parameter learns which positions should interact strongly."},
            {"step_range": [8, 11], "title": "AFT Forward: Element-wise Attention", "explanation": "Q is passed through sigmoid (not used in dot products). K is exponentiated and multiplied with V element-wise. The position bias weights (softmaxed) determine how to combine key-value products across positions. Finally, the sigmoid query gates the result. This avoids the quadratic cost of computing all pairwise attention scores."},
            {"step_range": [12, 14], "title": "AFT Output", "explanation": "Input (2, 4, 8) produces output (2, 4, 8). The learned position biases allow the model to capture positional relationships without explicit dot-product attention. Inspect `out` in the Tensor Inspector. Compare the Computational Graph with standard attention -- AFT has a simpler structure with element-wise operations instead of matrix multiplications."},
        ],
    },
    "tfm-retro": {
        "title": "RETRO: Retrieval-Enhanced Transformer",
        "description": "Augment generation with retrieved documents via cross-attention.",
        "category": "transformers",
        "estimated_minutes": 7,
        "prerequisites": ["tfm-encoder-decoder"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
d_model = 16
query = torch.randn(2, 6, d_model)
retrieved = torch.randn(2, 6, 3, d_model)
retrieved_flat = retrieved.reshape(2, 18, d_model)
cross_attn = nn.MultiheadAttention(embed_dim=d_model, num_heads=4, batch_first=True)
attended, _ = cross_attn(query, retrieved_flat, retrieved_flat)
output = query + attended
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Setup", "explanation": "We set d_model=16 and create the query tensor. RETRO augments language models by retrieving relevant documents from a database and attending to them during generation."},
            {"step_range": [3, 5], "title": "Retrieved Documents", "explanation": "For each of the 6 query positions, we have 3 retrieved documents, each with d_model=16 features. Shape is (2, 6, 3, 16). We flatten the retrieval dimensions to (2, 18, 16) so the cross-attention layer can process it. In practice, these come from a nearest-neighbor lookup in a document database."},
            {"step_range": [6, 7], "title": "Cross-Attention to Retrieved Context", "explanation": "Multi-head cross-attention lets each query token attend to all 18 retrieved token representations. This is how the model incorporates external knowledge -- the query attends to relevant retrieved passages. Inspect `attended` -- shape (2, 6, 16), same as query."},
            {"step_range": [8, 8], "title": "Residual Integration", "explanation": "`query + attended` combines the original representation with the retrieved information via a residual connection. The model can choose how much to rely on retrieved knowledge vs. its own parameters. This architecture allows smaller models to achieve performance comparable to much larger ones by leveraging external memory."},
        ],
    },
    "tfm-compressive": {
        "title": "Compressive Transformer",
        "description": "Compress old memories to extend context without growing compute cost.",
        "category": "transformers",
        "estimated_minutes": 7,
        "prerequisites": ["tfm-xl"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
d_model = 16
layer = nn.TransformerEncoderLayer(d_model=d_model, nhead=4, dim_feedforward=32, batch_first=True)
mem = torch.randn(1, 8, d_model)
compress = nn.Linear(d_model, d_model)
c_mem = compress(mem[:, :4, :])
seg = torch.randn(1, 4, d_model)
extended = torch.cat([c_mem, mem[:, 4:, :], seg], dim=1)
out = layer(extended)
""",
        "annotations": [
            {"step_range": [0, 3], "title": "Setup", "explanation": "We create a transformer layer and a memory buffer of 8 tokens. The Compressive Transformer extends Transformer-XL by compressing old memories instead of discarding them, enabling much longer effective context."},
            {"step_range": [4, 6], "title": "Memory Compression", "explanation": "The oldest 4 memory tokens are compressed through a linear layer. This reduces the detail but preserves the essential information in a compact form. `c_mem` has shape (1, 4, 16) -- same dimensions but the representations are compressed summaries of older context. In practice, compression could use convolution, attention, or pooling."},
            {"step_range": [7, 8], "title": "Extended Context", "explanation": "We concatenate: compressed memories (4 tokens) + recent memories (4 tokens) + current segment (4 tokens) = 12 tokens total. This three-tier structure gives the model access to distant compressed context, recent detailed context, and current input. Inspect `extended` -- shape is (1, 12, 16)."},
            {"step_range": [9, 9], "title": "Processing with Full Context", "explanation": "The transformer layer processes all 12 tokens together. Current segment tokens can attend to both recent and compressed memories, effectively extending the context window without quadratic cost growth. The output has shape (1, 12, 16). In the Computational Graph, notice how the compressed path feeds into the attention computation."},
        ],
    },
    "tfm-feedback": {
        "title": "Feedback Transformer",
        "description": "Feed the last output back as input for iterative refinement.",
        "category": "transformers",
        "estimated_minutes": 5,
        "prerequisites": ["tfm-encoder-decoder"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
d_model = 16
layer = nn.TransformerEncoderLayer(d_model=d_model, nhead=4, dim_feedforward=32, batch_first=True)
x = torch.randn(1, 6, d_model)
out1 = layer(x)
feedback = out1[:, -1:, :].expand_as(x)
combined = x + 0.1 * feedback
out2 = layer(combined)
""",
        "annotations": [
            {"step_range": [0, 3], "title": "Setup", "explanation": "We create a transformer encoder layer and input x with shape (1, 6, 16). The Feedback Transformer processes input multiple times, feeding the output back as additional context. This allows iterative refinement of representations."},
            {"step_range": [4, 4], "title": "First Pass", "explanation": "The transformer processes x normally, producing `out1` with shape (1, 6, 16). This is the initial representation before any feedback. Inspect `out1` to see the first-pass output."},
            {"step_range": [5, 6], "title": "Feedback Connection", "explanation": "We take the LAST token's output from the first pass and expand it to match the full sequence shape. This is multiplied by 0.1 (a small weight) and added to the original input. The feedback signal carries information from the full first-pass computation back to each position. This is similar to how recurrent networks reprocess information."},
            {"step_range": [7, 8], "title": "Second Pass with Feedback", "explanation": "The transformer processes the feedback-enhanced input. `out2` benefits from two passes of processing -- each token now has information from the first pass's global computation. Compare `out1` and `out2` in the Tensor Inspector -- they should differ because the feedback signal modifies the input. This iterative approach can improve representation quality without adding parameters."},
        ],
    },
    "tfm-fast-weights": {
        "title": "Fast Weight Programmers",
        "description": "Learn to write and read from a dynamically updated weight matrix.",
        "category": "transformers",
        "estimated_minutes": 5,
        "prerequisites": ["tfm-attention"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
d_model = 8
seq_len = 4
batch = 2
q = torch.randn(batch, seq_len, d_model)
k = torch.randn(batch, seq_len, d_model)
v = torch.randn(batch, seq_len, d_model)
W = torch.zeros(batch, d_model, d_model)
lr = 0.1
outputs = []
for t in range(seq_len):
    W = W + lr * torch.bmm(k[:, t:t+1, :].transpose(1,2), v[:, t:t+1, :])
    out_t = torch.bmm(q[:, t:t+1, :], W)
    outputs.append(out_t)
output = torch.cat(outputs, dim=1)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the fast weight programmer."},
            {"step_range": [2, 8], "title": "Setup Q, K, V and Fast Weight Matrix", "explanation": "We create query, key, and value tensors for 2 batches, 4 timesteps, and 8 dimensions. The key innovation is W, a (batch, d_model, d_model) weight matrix initialized to zeros. This matrix is dynamically updated at each timestep, serving as a fast associative memory. The learning rate controls how quickly new associations are written."},
            {"step_range": [9, 20], "title": "Sequential Processing with Dynamic Weights", "explanation": "At each timestep t: (1) Write to memory: W += lr * k_t^T * v_t creates an outer-product association between key and value. (2) Read from memory: out_t = q_t * W retrieves values associated with the current query. This is equivalent to linear attention but makes the write-then-read mechanism explicit. The weight matrix accumulates associations over time."},
            {"step_range": [21, 24], "title": "Concatenated Output", "explanation": "All timestep outputs are concatenated into shape (2, 4, 8). Each output was produced by querying the fast weight matrix, which grew richer at each step. Token 0 reads from an empty matrix, while token 3 reads from a matrix with 3 stored associations. This provides a mechanistic view of how attention works as memory. Check the Computational Graph to see the sequential dependency."},
        ],
    },
    "tfm-glu": {
        "title": "Gated Linear Units (GLU)",
        "description": "A gated FFN variant where one branch controls the information flow of the other.",
        "category": "transformers",
        "estimated_minutes": 4,
        "prerequisites": ["tfm-ffn"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class GLU_FFN(nn.Module):
    def __init__(self, d_model, d_ff):
        super().__init__()
        self.w1 = nn.Linear(d_model, d_ff)
        self.v = nn.Linear(d_model, d_ff)
        self.w2 = nn.Linear(d_ff, d_model)
    def forward(self, x):
        return self.w2(torch.sigmoid(self.v(x)) * self.w1(x))
glu_ffn = GLU_FFN(d_model=16, d_ff=32)
x = torch.randn(2, 4, 16)
out = glu_ffn(x)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the GLU FFN."},
            {"step_range": [2, 6], "title": "GLU FFN Architecture", "explanation": "Unlike a standard FFN with one expansion path, GLU has TWO parallel projections: w1 produces content and v produces a gate via sigmoid. The gate (values in [0,1]) controls how much of the content passes through. w2 then contracts back to d_model. This gating mechanism is used in PaLM, LLaMA, and many modern LLMs because it improves training stability and performance."},
            {"step_range": [7, 8], "title": "Forward Pass", "explanation": "Input (2, 4, 16) is split into two paths: sigmoid(v(x)) produces gates in [0,1], w1(x) produces content. Their element-wise product is projected back by w2. Output shape is (2, 4, 16). Inspect `out` in the Tensor Inspector. In the Computational Graph, notice the two parallel linear branches merging via multiplication -- this is the gating mechanism."},
        ],
    },
    "tfm-mlm": {
        "title": "Masked Language Modeling (BERT-style)",
        "description": "Mask tokens in a sequence and train the model to predict them.",
        "category": "transformers",
        "estimated_minutes": 5,
        "prerequisites": ["tfm-encoder-decoder"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
vocab_size, d_model, seq_len = 50, 16, 8
embedding = nn.Embedding(vocab_size, d_model)
encoder = nn.TransformerEncoderLayer(d_model=d_model, nhead=4, dim_feedforward=32, batch_first=True)
head = nn.Linear(d_model, vocab_size)
tokens = torch.randint(0, vocab_size, (2, seq_len))
mask_pos = torch.tensor([2, 5])
tokens[:, mask_pos] = 0
embedded = embedding(tokens)
encoded = encoder(embedded)
masked_out = encoded[:, mask_pos, :]
logits = head(masked_out)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules to build a masked language model."},
            {"step_range": [2, 5], "title": "Model Components", "explanation": "We set up: an embedding layer (50 vocab -> 16 dim), a transformer encoder layer for contextual processing, and a prediction head (16 dim -> 50 vocab). This is the BERT architecture in miniature: embed, encode with bidirectional attention, predict masked tokens."},
            {"step_range": [6, 9], "title": "Masking and Embedding", "explanation": "Random tokens are created, then positions 2 and 5 are masked (set to 0). The embedding layer converts token IDs to vectors. The key difference from GPT: there is no causal mask, so the encoder sees ALL tokens including those after the masked positions. This bidirectional context is what makes BERT powerful for understanding tasks."},
            {"step_range": [10, 12], "title": "Predicting Masked Tokens", "explanation": "The encoder processes the full sequence with bidirectional attention. We extract representations only at the masked positions. The prediction head maps these to vocabulary logits -- a probability distribution over all 50 possible tokens. Inspect `logits` shape: (2, 2, 50) -- 2 batches, 2 masked positions, 50 vocab scores. In training, cross-entropy loss would compare these against the original tokens."},
        ],
    },
    "tfm-gmlp": {
        "title": "gMLP: Spatial Gating Unit",
        "description": "An attention-free architecture that uses spatial projections for token mixing.",
        "category": "transformers",
        "estimated_minutes": 5,
        "prerequisites": ["tfm-ffn"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class SpatialGatingUnit(nn.Module):
    def __init__(self, d_model, seq_len):
        super().__init__()
        self.norm = nn.LayerNorm(d_model // 2)
        self.proj = nn.Linear(seq_len, seq_len)
    def forward(self, x):
        u, v = x.chunk(2, dim=-1)
        v = self.proj(self.norm(v).transpose(1,2)).transpose(1,2)
        return u * v
sgu = SpatialGatingUnit(d_model=16, seq_len=6)
x = torch.randn(2, 6, 16)
out = sgu(x)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the gMLP spatial gating unit."},
            {"step_range": [2, 5], "title": "Spatial Gating Unit Architecture", "explanation": "The SGU splits input channels into two halves: u (content) and v (gate). The gate half is normalized, transposed, and processed by a spatial projection (Linear over the sequence dimension), then transposed back. This spatial projection allows information to flow between token positions -- replacing the role of attention. The content half is gated by the processed spatial information."},
            {"step_range": [6, 7], "title": "Input", "explanation": "Input x has shape (2, 6, 16). It will be split along the last dimension into u and v, each with 8 features."},
            {"step_range": [8, 9], "title": "Spatial Gating", "explanation": "v is transposed to (2, 8, 6), projected along the sequence dimension (6->6), and transposed back. This lets each position's gate be informed by all other positions. The element-wise product u * v gates the content based on spatially-mixed information. Output shape is (2, 6, 8) -- note the halved feature dimension. Inspect `out` to see the gated output."},
        ],
    },
    "tfm-primer": {
        "title": "Primer: Depthwise Conv + Squared ReLU",
        "description": "Architecture improvements found by neural architecture search: depthwise convolutions and squared activations.",
        "category": "transformers",
        "estimated_minutes": 5,
        "prerequisites": ["tfm-encoder-decoder"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class PrimerBlock(nn.Module):
    def __init__(self, d_model):
        super().__init__()
        self.dconv = nn.Conv1d(d_model, d_model, 3, padding=1, groups=d_model)
        self.attn = nn.MultiheadAttention(d_model, num_heads=4, batch_first=True)
        self.ffn = nn.Sequential(nn.Linear(d_model, d_model*2), nn.GELU(), nn.GELU(), nn.Linear(d_model*2, d_model))
        self.norm = nn.LayerNorm(d_model)
    def forward(self, x):
        x = x + self.dconv(x.transpose(1,2)).transpose(1,2)
        att, _ = self.attn(x, x, x)
        x = self.norm(x + att)
        return self.norm(x + self.ffn(x))
block = PrimerBlock(d_model=16)
x = torch.randn(2, 6, 16)
out = block(x)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the Primer block."},
            {"step_range": [2, 7], "title": "Primer Block Architecture", "explanation": "The Primer block has three key modifications from a standard transformer: (1) a depthwise Conv1d (groups=d_model) before attention for local token mixing, (2) standard multi-head attention, (3) an FFN with doubled GELU activation (GELU applied twice) instead of ReLU. These changes were discovered through neural architecture search and improve training efficiency."},
            {"step_range": [8, 9], "title": "Depthwise Convolution", "explanation": "Before attention, a depthwise 1D convolution processes each channel independently across the sequence. This adds local context that attention might miss. The conv is applied after transposing (seq_len and d_model swap), then transposed back. The residual connection preserves the original information."},
            {"step_range": [10, 12], "title": "Attention + FFN with Squared GELU", "explanation": "Standard self-attention with residual connection and layer norm. The FFN uses GELU twice (squared activation) which creates a stronger non-linearity. Output shape is (2, 6, 16). Inspect `out` in the Tensor Inspector -- the combination of local convolution, global attention, and squared activation produces richer representations."},
        ],
    },
    "tfm-hourglass": {
        "title": "Hourglass Transformer",
        "description": "Reduce sequence length in the middle layers, then upsample -- like a U-Net for sequences.",
        "category": "transformers",
        "estimated_minutes": 7,
        "prerequisites": ["tfm-encoder-decoder"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
d_model = 16
encoder = nn.TransformerEncoderLayer(d_model=d_model, nhead=4, dim_feedforward=32, batch_first=True)
x = torch.randn(1, 8, d_model)
top = encoder(x)
pooled = top.reshape(1, 4, 2, d_model).mean(dim=2)
mid_encoder = nn.TransformerEncoderLayer(d_model=d_model, nhead=4, dim_feedforward=32, batch_first=True)
mid = mid_encoder(pooled)
upsampled = mid.repeat_interleave(2, dim=1)
combined = top + upsampled
out = encoder(combined)
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Setup", "explanation": "We create a transformer encoder layer and input with 8 tokens. The Hourglass Transformer reduces sequence length in middle layers (like a U-Net) to save computation on long sequences while preserving fine-grained information at the top and bottom layers."},
            {"step_range": [3, 5], "title": "Top Layer and Downsampling", "explanation": "The top encoder processes all 8 tokens at full resolution. Then we downsample by reshaping (1, 8, 16) to (1, 4, 2, 16) and averaging pairs of adjacent tokens, producing (1, 4, 16). This halves the sequence length, reducing attention cost by 4x in the middle layer."},
            {"step_range": [6, 7], "title": "Middle Layer: Reduced Resolution", "explanation": "The middle encoder processes only 4 tokens instead of 8. Self-attention cost is quadratic in sequence length, so halving the tokens gives 4x speedup. This layer captures broad, global patterns at reduced resolution. Inspect `mid` -- shape is (1, 4, 16)."},
            {"step_range": [8, 11], "title": "Upsample and Combine", "explanation": "`repeat_interleave(2, dim=1)` doubles the sequence back to 8 tokens by repeating each token. The upsampled mid-layer output is added to the top-layer output via a skip connection, then processed by another encoder. This preserves fine details from the top layer while incorporating global patterns from the middle. Output shape is (1, 8, 16)."},
        ],
    },
    "tfm-knn-lm": {
        "title": "kNN Language Model",
        "description": "Augment a language model with nearest-neighbor lookup in a datastore.",
        "category": "transformers",
        "estimated_minutes": 7,
        "prerequisites": ["tfm-encoder-decoder"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn.functional as F
datastore_keys = torch.randn(100, 16)
datastore_vals = torch.randint(0, 50, (100,))
query = torch.randn(1, 16)
dists = torch.cdist(query, datastore_keys)
k_dists, k_idx = dists.topk(5, largest=False)
k_vals = datastore_vals[k_idx.squeeze()]
knn_probs = F.softmax(-k_dists.squeeze(), dim=-1)
knn_pred = (knn_probs.unsqueeze(-1) * F.one_hot(k_vals, 50).float()).sum(dim=0)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and functional operations for the kNN language model."},
            {"step_range": [2, 3], "title": "Building the Datastore", "explanation": "The datastore contains 100 entries: keys are 16-dimensional vectors (context representations from a pretrained LM) and values are token IDs (0-49). In practice, this is built by running a trained LM over a corpus and storing each position's hidden state as the key and the next token as the value."},
            {"step_range": [4, 6], "title": "Nearest Neighbor Lookup", "explanation": "`torch.cdist` computes L2 distances between the query and all 100 datastore keys. `topk(5, largest=False)` finds the 5 closest neighbors. Inspect `k_dists` and `k_idx` -- these are the distances and indices of the 5 most similar contexts in the datastore."},
            {"step_range": [7, 9], "title": "kNN Prediction", "explanation": "Distances are converted to probabilities via softmax (closer neighbors get higher weight). The kNN prediction combines the 5 neighbors' token values weighted by their proximity. `knn_pred` is a probability distribution over 50 tokens. In practice, this is interpolated with the LM's own softmax predictions for better performance, especially on rare patterns."},
        ],
    },
    # ══════════════════════════════════════════════════════════
    # BATCH 2: GENERATIVE (GANs)
    # ══════════════════════════════════════════════════════════
    "gan-dcgan": {
        "title": "DCGAN: Deep Convolutional GAN",
        "description": "Convolutional generator and discriminator for image generation.",
        "category": "generative",
        "estimated_minutes": 5,
        "prerequisites": ["gan-original", "vision-cnn-basics"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
G = nn.Sequential(nn.ConvTranspose2d(4, 8, 4, 1, 0), nn.BatchNorm2d(8), nn.ReLU(), nn.ConvTranspose2d(8, 1, 4, 2, 1), nn.Tanh())
D = nn.Sequential(nn.Conv2d(1, 8, 4, 2, 1), nn.LeakyReLU(0.2), nn.Conv2d(8, 1, 4, 1, 0), nn.Sigmoid())
z = torch.randn(4, 4, 1, 1)
fake = G(z)
score = D(fake)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the DCGAN architecture."},
            {"step_range": [2, 3], "title": "Convolutional Generator and Discriminator", "explanation": "The Generator uses ConvTranspose2d (transposed convolutions) to upsample from a small latent code to an image. BatchNorm stabilizes training, and Tanh produces pixel values in [-1,1]. The Discriminator uses Conv2d to downsample the image to a single probability score. LeakyReLU (slope 0.2) prevents dead neurons in the discriminator."},
            {"step_range": [4, 5], "title": "Image Generation", "explanation": "Noise z has shape (4, 4, 1, 1) -- 4 samples of 4-channel 1x1 feature maps. The generator upsamples this to fake images. Inspect `fake` to see the generated image dimensions. ConvTranspose2d is the key operation that increases spatial resolution."},
            {"step_range": [6, 6], "title": "Discriminator Scoring", "explanation": "The discriminator scores the generated images. `score` contains probabilities near 0 (fake) or 1 (real) for each image. Before training, scores are random. In the Computational Graph, trace the full path from noise z through the generator to the discriminator score."},
        ],
    },
    "gan-wgan": {
        "title": "WGAN: Wasserstein GAN",
        "description": "Replace BCE loss with Wasserstein distance and clip critic weights.",
        "category": "generative",
        "estimated_minutes": 5,
        "prerequisites": ["gan-original"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
G = nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, 2))
D = nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Linear(16, 1))
z = torch.randn(8, 4)
fake = G(z)
real = torch.randn(8, 2)
d_loss = -D(real).mean() + D(fake.detach()).mean()
g_loss = -D(fake).mean()
for p in D.parameters():
    p.data.clamp_(-0.01, 0.01)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the Wasserstein GAN."},
            {"step_range": [2, 6], "title": "Generator, Critic, and Data", "explanation": "WGAN replaces the discriminator with a 'critic' (D) that outputs unbounded scores instead of probabilities -- no Sigmoid at the end. The generator maps 4D noise to 2D data. `fake.detach()` prevents gradients from flowing through G when training the critic. Real data is sampled from a normal distribution."},
            {"step_range": [7, 8], "title": "Wasserstein Loss", "explanation": "The critic loss is the difference between scores on real and fake data: d_loss = -E[D(real)] + E[D(fake)]. The generator loss is g_loss = -E[D(fake)]. This loss approximates the Wasserstein (Earth Mover's) distance between real and fake distributions. Unlike BCE, this provides meaningful gradients even when distributions don't overlap."},
            {"step_range": [9, 13], "title": "Weight Clipping", "explanation": "WGAN requires the critic to be Lipschitz-continuous. Weight clipping to [-0.01, 0.01] enforces this constraint. This is a simple but crude approach -- WGAN-GP improves upon it with gradient penalty. The clipping ensures the critic function doesn't change too rapidly, which is necessary for the Wasserstein distance to be valid."},
        ],
    },
    "gan-wgan-gp": {
        "title": "WGAN-GP: Gradient Penalty",
        "description": "Replace weight clipping with a gradient penalty for better training stability.",
        "category": "generative",
        "estimated_minutes": 5,
        "prerequisites": ["gan-wgan"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
G = nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, 2))
D = nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Linear(16, 1))
z = torch.randn(8, 4)
fake = G(z)
real = torch.randn(8, 2)
eps = torch.rand(8, 1)
interp = (eps * real + (1 - eps) * fake.detach()).requires_grad_(True)
d_interp = D(interp)
grads = torch.autograd.grad(d_interp.sum(), interp, create_graph=True)[0]
gp = ((grads.norm(2, dim=1) - 1) ** 2).mean()
d_loss = -D(real).mean() + D(fake.detach()).mean() + 10 * gp
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the WGAN with gradient penalty."},
            {"step_range": [2, 6], "title": "Networks and Data", "explanation": "Same generator and critic as WGAN, but WGAN-GP removes weight clipping in favor of a gradient penalty. This allows the critic to have unconstrained weights while still satisfying the Lipschitz constraint, leading to better training dynamics."},
            {"step_range": [7, 10], "title": "Gradient Penalty Computation", "explanation": "Interpolated points are created between real and fake data using random eps. `torch.autograd.grad` computes the critic's gradient with respect to these interpolated inputs. The penalty encourages the gradient norm to be 1 everywhere (the optimal Lipschitz constant). `create_graph=True` allows backpropagation through the gradient computation itself."},
            {"step_range": [11, 12], "title": "Total Critic Loss", "explanation": "The total loss combines the Wasserstein distance (-D(real).mean() + D(fake).mean()) with the gradient penalty scaled by lambda=10. This is more stable than weight clipping and allows the critic to learn more complex functions. Inspect `gp` in the Tensor Inspector -- it measures how far the gradient norms are from 1."},
        ],
    },
    "gan-cyclegan": {
        "title": "CycleGAN: Unpaired Image Translation",
        "description": "Two generators translate between domains with a cycle-consistency loss.",
        "category": "generative",
        "estimated_minutes": 7,
        "prerequisites": ["gan-dcgan"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
G_AB = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 4), nn.Tanh())
G_BA = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 4), nn.Tanh())
D_A = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 1), nn.Sigmoid())
real_A = torch.randn(4, 4)
real_B = torch.randn(4, 4)
fake_B = G_AB(real_A)
cycle_A = G_BA(fake_B)
cycle_loss = nn.functional.l1_loss(cycle_A, real_A)
d_score = D_A(real_A)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the CycleGAN architecture."},
            {"step_range": [2, 4], "title": "Two Generators and a Discriminator", "explanation": "CycleGAN has TWO generators: G_AB translates domain A to B (e.g., horses to zebras), G_BA translates B to A. D_A discriminates real domain A images from translated ones. In practice, there is also a D_B for the reverse direction. This architecture enables unpaired image-to-image translation."},
            {"step_range": [5, 8], "title": "Forward Translation and Cycle", "explanation": "real_A is translated to domain B via G_AB, producing fake_B. Then G_BA translates fake_B back to domain A, producing cycle_A. The cycle consistency loss (L1 distance between cycle_A and real_A) ensures the translation preserves content -- translating A->B->A should recover the original. Inspect `cycle_loss` -- lower is better."},
            {"step_range": [9, 10], "title": "Discriminator and Full Objective", "explanation": "D_A evaluates whether domain A samples look real. The full CycleGAN loss combines adversarial losses (fool both discriminators) with cycle consistency (A->B->A and B->A->B both recover the originals). This elegant constraint enables learning translations without paired examples. Check the Computational Graph for the cycle path: real_A -> G_AB -> G_BA -> cycle_loss."},
        ],
    },
    "gan-stylegan2": {
        "title": "StyleGAN2: Style-Based Generation",
        "description": "A mapping network transforms noise to a style vector that modulates generation.",
        "category": "generative",
        "estimated_minutes": 7,
        "prerequisites": ["gan-dcgan"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class MappingNet(nn.Module):
    def __init__(self, z_dim, w_dim):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(z_dim, w_dim), nn.LeakyReLU(0.2), nn.Linear(w_dim, w_dim))
    def forward(self, z):
        return self.net(z)
class StyleBlock(nn.Module):
    def __init__(self, w_dim, dim):
        super().__init__()
        self.style = nn.Linear(w_dim, dim)
        self.conv = nn.Linear(dim, dim)
    def forward(self, x, w):
        s = self.style(w).unsqueeze(1)
        return self.conv(x) * s
mapping = MappingNet(4, 8)
style_block = StyleBlock(8, 16)
z = torch.randn(2, 4)
w = mapping(z)
x = torch.randn(2, 4, 16)
out = style_block(x, w)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the StyleGAN2 components."},
            {"step_range": [2, 5], "title": "Mapping Network", "explanation": "The mapping network transforms random noise z (from a simple distribution) to an intermediate latent space w (a learned distribution). This disentangles the latent space -- different dimensions of w control different visual attributes (pose, hair color, etc.). LeakyReLU preserves gradient flow for negative values."},
            {"step_range": [6, 9], "title": "Style Block", "explanation": "The StyleBlock modulates feature maps using the style vector w. The style linear layer converts w to per-channel scaling factors. These are multiplied with the convolved features, controlling the 'style' at each layer. Different layers control different levels of detail: early layers control pose/structure, later layers control colors/textures."},
            {"step_range": [10, 13], "title": "Style-Based Generation", "explanation": "Noise z (2, 4) is mapped to style w (2, 8), then the style modulates feature map x (2, 4, 16). The style vector s is unsqueezed to (2, 1, 16) for broadcasting across spatial positions. Output has shape (2, 4, 16). Inspect `w` and `out` -- the same style is applied uniformly across all spatial positions, but each channel is scaled differently."},
        ],
    },
    # ══════════════════════════════════════════════════════════
    # BATCH 2: GENERATIVE (Diffusion)
    # ══════════════════════════════════════════════════════════
    "diff-ddim": {
        "title": "DDIM: Deterministic Diffusion Sampling",
        "description": "Skip timesteps for faster sampling by predicting x0 directly.",
        "category": "generative",
        "estimated_minutes": 5,
        "prerequisites": ["diff-ddpm"],
        "source": "labml.ai",
        "code": """\
import torch
T = 10
beta = torch.linspace(0.0001, 0.02, T)
alpha = 1 - beta
alpha_bar = torch.cumprod(alpha, dim=0)
x0 = torch.randn(4, 2)
noise = torch.randn_like(x0)
xt = torch.sqrt(alpha_bar[9]) * x0 + torch.sqrt(1 - alpha_bar[9]) * noise
predicted_noise = noise + 0.1 * torch.randn_like(noise)
t_prev = 7
x0_pred = (xt - torch.sqrt(1 - alpha_bar[9]) * predicted_noise) / torch.sqrt(alpha_bar[9])
xt_prev = torch.sqrt(alpha_bar[t_prev]) * x0_pred + torch.sqrt(1 - alpha_bar[t_prev]) * predicted_noise
""",
        "annotations": [
            {"step_range": [0, 4], "title": "Noise Schedule", "explanation": "Same noise schedule as DDPM: beta increases linearly, alpha_bar decays via cumulative product. DDIM uses the same forward process but a different reverse process that can skip timesteps."},
            {"step_range": [5, 7], "title": "Forward Noising", "explanation": "We noise clean data x0 to timestep t=9 (near full noise). `predicted_noise` simulates an imperfect noise prediction model (true noise + small error). In practice, this comes from a trained UNet."},
            {"step_range": [8, 9], "title": "DDIM Reverse: Skip to t=7", "explanation": "DDIM's key innovation: instead of going step-by-step (t=9->8->7->...), we can jump directly from t=9 to t=7 (or any earlier timestep). First, we estimate x0 from the current noisy sample and predicted noise using the closed-form formula. Inspect `x0_pred` -- it should be close to the original x0."},
            {"step_range": [10, 11], "title": "Deterministic Jump", "explanation": "Using the predicted x0, we re-noise to timestep t_prev=7 using the DDIM formula. This is deterministic (no added noise), unlike DDPM which adds random noise at each step. This allows DDIM to generate the same output from the same noise, and to use far fewer steps (e.g., 50 instead of 1000). Compare `xt_prev` with `xt` -- it should be less noisy."},
        ],
    },
    "diff-latent": {
        "title": "Latent Diffusion",
        "description": "Run the diffusion process in a compressed latent space for efficiency.",
        "category": "generative",
        "estimated_minutes": 7,
        "prerequisites": ["diff-ddpm"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
encoder = nn.Sequential(nn.Linear(16, 8), nn.ReLU(), nn.Linear(8, 4))
decoder = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 16))
x = torch.randn(4, 16)
z = encoder(x)
noise = torch.randn_like(z) * 0.5
z_noisy = z + noise
predicted_noise = torch.randn_like(z)
loss = nn.functional.mse_loss(predicted_noise, noise)
z_denoised = z_noisy - predicted_noise
x_recon = decoder(z_denoised)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the latent diffusion model."},
            {"step_range": [2, 4], "title": "Autoencoder: Compress and Decompress", "explanation": "An encoder compresses 16-dim data to a 4-dim latent space (4x compression), and a decoder reconstructs it. The diffusion process operates in this small latent space instead of the high-dimensional data space, dramatically reducing computation. This is the key insight behind Stable Diffusion. Inspect `z` -- shape (4, 4), much smaller than the original (4, 16)."},
            {"step_range": [5, 8], "title": "Diffusion in Latent Space", "explanation": "Noise is added to the latent codes (not the original data). A denoising model (simulated here with random noise) predicts the noise. MSE loss trains the model to accurately predict the noise. Because the latent space is 4x smaller, diffusion is 16x faster (quadratic in dimension for attention-based denoisers)."},
            {"step_range": [9, 11], "title": "Decode Back to Data Space", "explanation": "The predicted noise is subtracted from the noisy latent to get a denoised latent. The decoder maps this back to the original 16-dimensional data space. Compare `x_recon` with `x` in the Tensor Inspector -- with a trained model, these would be nearly identical. The full pipeline: encode -> noise -> denoise -> decode."},
        ],
    },
    "diff-stable": {
        "title": "Stable Diffusion: Text-Conditioned Generation",
        "description": "Cross-attention between text embeddings and latent representations for text-to-image.",
        "category": "generative",
        "estimated_minutes": 7,
        "prerequisites": ["diff-latent", "tfm-encoder-decoder"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
text_encoder = nn.Embedding(20, 16)
prompt_tokens = torch.tensor([1, 5, 3, 7, 2])
text_embeds = text_encoder(prompt_tokens).unsqueeze(0)
latent = torch.randn(1, 4)
cross_attn = nn.MultiheadAttention(embed_dim=16, num_heads=4, batch_first=True)
latent_proj = nn.Linear(4, 16)(latent).unsqueeze(1)
attended, _ = cross_attn(latent_proj, text_embeds, text_embeds)
decoder = nn.Linear(16, 64)
image = decoder(attended.squeeze(1))
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the text-conditioned diffusion pipeline."},
            {"step_range": [2, 4], "title": "Text Encoding", "explanation": "A text encoder (simplified as an embedding layer) converts 5 prompt tokens into 16-dimensional embeddings. In Stable Diffusion, this would be a CLIP text encoder producing rich semantic representations. `text_embeds` has shape (1, 5, 16) -- the text conditioning signal."},
            {"step_range": [5, 8], "title": "Cross-Attention: Text Guides Generation", "explanation": "The latent code (1, 4) is projected to match d_model=16 and used as the query. Text embeddings serve as keys and values. Cross-attention allows the latent representation to selectively attend to relevant parts of the text prompt. This is how 'a red cat' produces red cats -- the denoising network attends to 'red' and 'cat' at appropriate spatial locations."},
            {"step_range": [9, 10], "title": "Decoding to Image", "explanation": "The text-conditioned latent is decoded to a 64-dimensional 'image' representation. In real Stable Diffusion, this decoding happens after multiple denoising steps, and the VAE decoder produces a full-resolution image. Inspect `image` shape (1, 64). The full pipeline: text -> encode -> cross-attend with latent -> denoise iteratively -> decode to image."},
        ],
    },
    # ══════════════════════════════════════════════════════════
    # BATCH 2: TRAINING TECHNIQUES (continued)
    # ══════════════════════════════════════════════════════════
    "train-advanced-optim": {
        "title": "AdamW: Adam with Weight Decay",
        "description": "AdamW decouples weight decay from gradient updates for better regularization.",
        "category": "training",
        "estimated_minutes": 5,
        "prerequisites": ["train-sgd-adam"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
X = torch.randn(16, 2)
y = (X[:, 0] * 2 + X[:, 1]).unsqueeze(1)
model = nn.Linear(2, 1)
opt = torch.optim.AdamW(model.parameters(), lr=0.01, weight_decay=0.1)
loss1 = nn.functional.mse_loss(model(X), y)
opt.zero_grad()
loss1.backward()
opt.step()
loss2 = nn.functional.mse_loss(model(X), y)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the AdamW optimizer demonstration."},
            {"step_range": [2, 5], "title": "Setup", "explanation": "A simple regression problem (y = 2*x1 + x2) with AdamW optimizer. AdamW decouples weight decay from the adaptive learning rate, applying decay directly to the weights: w = w * (1 - lr * weight_decay) - lr * grad. This is the preferred optimizer for modern transformers and LLMs. weight_decay=0.1 means weights shrink by 0.1% each step."},
            {"step_range": [6, 9], "title": "Training Step", "explanation": "Compute loss, zero gradients, backpropagate, and update. AdamW maintains per-parameter momentum and variance estimates (like Adam) but applies weight decay separately. This prevents large weights from being under-regularized, which happens with L2 regularization in Adam. Compare `loss1` (before) and `loss2` (after) in the Tensor Inspector."},
            {"step_range": [10, 10], "title": "After Step", "explanation": "Inspect `loss2` to see the improvement after one AdamW step. The weight decay helps prevent overfitting by penalizing large weights. In practice, AdamW with cosine learning rate scheduling is the standard training recipe for transformers."},
        ],
    },
    "train-lr-schedule": {
        "title": "Learning Rate Scheduling",
        "description": "Automatically decrease the learning rate during training for better convergence.",
        "category": "training",
        "estimated_minutes": 5,
        "prerequisites": ["train-sgd-adam"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
model = nn.Linear(2, 1)
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
scheduler = torch.optim.lr_scheduler.StepLR(optimizer, step_size=2, gamma=0.5)
lrs = []
for epoch in range(6):
    lr = optimizer.param_groups[0]['lr']
    lrs.append(lr)
    scheduler.step()
lr_tensor = torch.tensor(lrs)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for learning rate scheduling."},
            {"step_range": [2, 4], "title": "Optimizer and Scheduler", "explanation": "We create SGD with initial lr=0.1 and a StepLR scheduler that multiplies the learning rate by gamma=0.5 every step_size=2 epochs. The schedule is: epochs 0-1 at lr=0.1, epochs 2-3 at lr=0.05, epochs 4-5 at lr=0.025. High initial lr explores the loss landscape quickly, then lower lr fine-tunes."},
            {"step_range": [5, 22], "title": "Training Loop with Scheduling", "explanation": "Each epoch records the current learning rate and then calls scheduler.step() to potentially update it. After 6 epochs, lrs contains [0.1, 0.1, 0.05, 0.05, 0.025, 0.025]. The learning rate halves every 2 epochs. In practice, warmup + cosine decay is more common for transformers, but step decay illustrates the concept clearly."},
            {"step_range": [23, 25], "title": "Learning Rate History", "explanation": "Inspect `lr_tensor` in the Tensor Inspector to see the staircase decay pattern. The 6 recorded learning rates show the step-wise decrease. Good learning rate scheduling is critical for training performance -- too high lr causes divergence, too low causes slow convergence. Modern schedules like cosine annealing provide smooth decay."},
        ],
    },
    "train-groupnorm": {
        "title": "Group Normalization and Instance Normalization",
        "description": "GroupNorm divides channels into groups; InstanceNorm normalizes each channel independently.",
        "category": "training",
        "estimated_minutes": 5,
        "prerequisites": ["train-batchnorm"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
x = torch.randn(4, 8, 3, 3)
gn = nn.GroupNorm(num_groups=4, num_channels=8)
gn_out = gn(x)
inst_norm = nn.InstanceNorm2d(8)
in_out = inst_norm(x)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for normalization layers."},
            {"step_range": [2, 2], "title": "Input Data", "explanation": "x has shape (4, 8, 3, 3): batch of 4 images, 8 channels, 3x3 spatial. This represents feature maps from a convolutional layer."},
            {"step_range": [3, 4], "title": "Group Normalization", "explanation": "GroupNorm(4, 8) divides 8 channels into 4 groups of 2 channels each. It normalizes within each group independently. Unlike BatchNorm, GroupNorm does not depend on batch size -- it works identically for batch_size=1 or batch_size=1000. This makes it ideal for small batches, detection models, and video. Inspect `gn_out` -- each group has approximately zero mean and unit variance."},
            {"step_range": [5, 6], "title": "Instance Normalization", "explanation": "InstanceNorm2d normalizes each channel of each image independently (like GroupNorm with num_groups = num_channels). Shape (4, 8, 3, 3) has 4*8=32 independent normalizations, each over 3x3=9 values. InstanceNorm is especially effective for style transfer because it removes per-instance style information. Compare `in_out` with `gn_out` in the Tensor Inspector."},
        ],
    },
    "train-deepnorm": {
        "title": "DeepNorm: Scaling Transformers to 1000 Layers",
        "description": "A residual scaling trick that stabilizes training for very deep transformers.",
        "category": "training",
        "estimated_minutes": 5,
        "prerequisites": ["train-layernorm", "tfm-encoder-decoder"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
import math
N = 6
alpha = (2 * N) ** 0.25
d_model = 16
layer = nn.TransformerEncoderLayer(d_model=d_model, nhead=4, dim_feedforward=32, batch_first=True)
x = torch.randn(1, 4, d_model)
residual = x
out = layer(x)
deep_out = residual * alpha + out
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Imports", "explanation": "We import PyTorch, neural network modules, and math for the DeepNorm computation."},
            {"step_range": [3, 5], "title": "DeepNorm Scaling Factor", "explanation": "For N=6 layers, alpha = (2*6)^0.25 = 1.86. DeepNorm scales the residual connection by alpha before adding the sublayer output. Standard transformers use residual + sublayer, which can cause gradient explosion in very deep networks. DeepNorm proves that this simple scaling allows stable training with hundreds of layers."},
            {"step_range": [6, 8], "title": "Standard Transformer Layer", "explanation": "A standard transformer encoder layer processes x. In practice, DeepNorm also initializes sublayer weights with a factor of beta = (8*N)^(-0.25), making initial sublayer outputs small relative to the scaled residual."},
            {"step_range": [9, 10], "title": "DeepNorm Residual", "explanation": "`residual * alpha + out` amplifies the residual path. When alpha > 1, the identity mapping dominates the sublayer output, preventing gradient explosion during early training. As the model learns, the sublayer output grows to contribute meaningfully. Inspect `deep_out` and compare with a standard `residual + out` -- the DeepNorm version preserves more of the original signal."},
        ],
    },
    "train-distillation": {
        "title": "Knowledge Distillation",
        "description": "Train a small student network to mimic a larger teacher's soft predictions.",
        "category": "training",
        "estimated_minutes": 5,
        "prerequisites": ["foundations-workflow"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
import torch.nn.functional as F
teacher = nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, 3))
student = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 3))
x = torch.randn(8, 4)
with torch.no_grad():
    teacher_logits = teacher(x)
student_logits = student(x)
T = 4.0
soft_targets = F.softmax(teacher_logits / T, dim=1)
soft_preds = F.log_softmax(student_logits / T, dim=1)
distill_loss = F.kl_div(soft_preds, soft_targets, reduction='batchmean') * (T ** 2)
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Imports", "explanation": "We import PyTorch, neural network modules, and functional operations for knowledge distillation."},
            {"step_range": [3, 5], "title": "Teacher and Student Networks", "explanation": "The teacher is a larger network (4->16->3) and the student is smaller (4->8->3). The goal: train the student to match the teacher's behavior, transferring knowledge from the large model to the small one. The teacher runs with no_grad since we only need its predictions, not its gradients."},
            {"step_range": [6, 8], "title": "Soft Predictions", "explanation": "Temperature T=4.0 softens both teacher and student predictions. At high temperature, softmax produces more uniform distributions that reveal inter-class similarities (e.g., a '3' looks somewhat like an '8'). These soft targets contain richer information than hard labels. Inspect `soft_targets` -- values are more uniform than standard softmax."},
            {"step_range": [9, 12], "title": "Distillation Loss", "explanation": "KL divergence measures how different the student's soft predictions are from the teacher's. Multiplying by T^2 compensates for the reduced gradient magnitude at high temperature. The student learns not just which class is correct, but the relative probabilities of all classes -- this 'dark knowledge' transfers the teacher's understanding of data structure. Inspect `distill_loss` in the Tensor Inspector."},
        ],
    },
    "train-lora": {
        "title": "LoRA: Low-Rank Adaptation",
        "description": "Fine-tune large models efficiently by learning low-rank weight updates.",
        "category": "training",
        "estimated_minutes": 5,
        "prerequisites": ["tfm-gpt"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class LoRALinear(nn.Module):
    def __init__(self, in_f, out_f, rank=2):
        super().__init__()
        self.frozen = nn.Linear(in_f, out_f)
        self.frozen.weight.requires_grad = False
        self.A = nn.Parameter(torch.randn(in_f, rank) * 0.01)
        self.B = nn.Parameter(torch.zeros(rank, out_f))
    def forward(self, x):
        return self.frozen(x) + x @ self.A @ self.B
lora = LoRALinear(16, 16, rank=2)
x = torch.randn(4, 16)
out = lora(x)
total_params = sum(p.numel() for p in lora.parameters())
trainable = sum(p.numel() for p in lora.parameters() if p.requires_grad)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the LoRA implementation."},
            {"step_range": [2, 7], "title": "LoRA Architecture", "explanation": "LoRA adds a low-rank bypass to a frozen pretrained layer. The frozen linear has 16x16=256 parameters (not trained). LoRA adds two small matrices: A (16x2) and B (2x16) with only 16+32=48 trainable parameters. The output is frozen(x) + x @ A @ B. B is initialized to zeros so the initial behavior matches the original model exactly. The rank=2 bottleneck forces the adaptation to be low-rank."},
            {"step_range": [8, 9], "title": "LoRA Forward Pass", "explanation": "The frozen layer produces the base output, and the LoRA matrices add a low-rank correction. During inference, A @ B can be precomputed and merged with the frozen weight for zero overhead. Input (4, 16) produces output (4, 16). Check the Computational Graph -- two parallel paths merge via addition."},
            {"step_range": [10, 11], "title": "Parameter Efficiency", "explanation": "Inspect `total_params` and `trainable` in the Tensor Inspector. Total parameters include the frozen layer, but only the LoRA matrices are trainable. For a 16x16 layer with rank=2, we train ~48 parameters instead of 256 -- about 5x reduction. For billion-parameter models, LoRA reduces trainable parameters from billions to millions, enabling fine-tuning on a single GPU."},
        ],
    },
    "train-quantization": {
        "title": "Quantization: INT8 Compression",
        "description": "Reduce model size by converting float32 weights to int8 with minimal quality loss.",
        "category": "training",
        "estimated_minutes": 5,
        "prerequisites": ["tfm-gpt"],
        "source": "labml.ai",
        "code": """\
import torch
x = torch.randn(4, 4) * 10
scale = x.abs().max() / 127
x_int8 = (x / scale).round().clamp(-128, 127).to(torch.int8)
x_dequant = x_int8.float() * scale
error = (x - x_dequant).abs().mean()
""",
        "annotations": [
            {"step_range": [0, 0], "title": "Import", "explanation": "We import PyTorch for the quantization demonstration."},
            {"step_range": [1, 2], "title": "Original Data and Scale Factor", "explanation": "We create float32 data scaled by 10 (simulating model weights). The scale factor maps the float range to [-127, 127]. `scale = max(|x|) / 127` ensures the largest value maps to the int8 range boundary. Inspect `x` to see the original float values and `scale` for the computed scaling factor."},
            {"step_range": [3, 3], "title": "Quantize to INT8", "explanation": "Three steps: (1) divide by scale to map to [-127, 127], (2) round to nearest integer, (3) clamp to the int8 range [-128, 127]. The result is stored as int8, using 1 byte per value instead of 4 bytes (4x memory reduction). Inspect `x_int8` -- integer values that approximate the original floats."},
            {"step_range": [4, 5], "title": "Dequantize and Measure Error", "explanation": "`x_int8.float() * scale` converts back to float32. The error is the mean absolute difference between original and dequantized values. Inspect `error` -- it should be small relative to the data range, showing that int8 preserves most information. This 4x memory savings enables running larger models on limited hardware, which is why quantization is essential for LLM deployment."},
        ],
    },
    # ══════════════════════════════════════════════════════════
    # BATCH 2: SPECIALIZED
    # ══════════════════════════════════════════════════════════
    "spec-gat": {
        "title": "Graph Attention Network (GAT)",
        "description": "Apply attention to graph-structured data, learning which neighbors matter most.",
        "category": "specialized",
        "estimated_minutes": 5,
        "prerequisites": ["tfm-attention"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
import torch.nn.functional as F
class GATLayer(nn.Module):
    def __init__(self, in_f, out_f):
        super().__init__()
        self.W = nn.Linear(in_f, out_f, bias=False)
        self.a = nn.Linear(2 * out_f, 1, bias=False)
    def forward(self, x, adj):
        h = self.W(x)
        N = h.shape[0]
        hi = h.unsqueeze(1).expand(-1, N, -1)
        hj = h.unsqueeze(0).expand(N, -1, -1)
        e = F.leaky_relu(self.a(torch.cat([hi, hj], dim=-1)).squeeze(-1))
        attn = F.softmax(e.masked_fill(adj == 0, -1e9), dim=-1)
        return attn @ h
x = torch.randn(5, 4)
adj = (torch.rand(5, 5) > 0.5).float()
gat = GATLayer(4, 8)
out = gat(x, adj)
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Imports", "explanation": "We import PyTorch, neural network modules, and functional operations for the Graph Attention Network."},
            {"step_range": [3, 8], "title": "GAT Layer Architecture", "explanation": "The GAT layer has a feature projection W (in_f -> out_f) and an attention mechanism a that scores pairs of nodes. For each pair (i, j), it concatenates their features and computes an attention coefficient. The adjacency matrix masks out non-connected nodes so attention only flows along edges. This is attention adapted for irregular graph structures."},
            {"step_range": [9, 12], "title": "Computing Graph Attention", "explanation": "All pairwise node representations are created via unsqueeze and expand. The attention function concatenates pairs [hi, hj] and passes through a linear layer + LeakyReLU. `masked_fill` sets attention to -inf for non-edges (adj==0), so softmax gives them zero weight. The result is a NxN attention matrix where entry [i,j] is how much node i attends to neighbor j."},
            {"step_range": [13, 15], "title": "GAT Output", "explanation": "Input: 5 nodes with 4 features each, random adjacency. Output: 5 nodes with 8 features, where each node's representation is a weighted sum of its neighbors' transformed features. Inspect `out` shape (5, 8). Unlike standard GNNs that treat all neighbors equally, GAT learns which neighbors are most relevant for each node. Check `attn` to see the learned attention patterns."},
        ],
    },
    "spec-gatv2": {
        "title": "GATv2: Dynamic Graph Attention",
        "description": "An improved GAT that can compute dynamic attention based on both query and key nodes.",
        "category": "specialized",
        "estimated_minutes": 5,
        "prerequisites": ["spec-gat"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
import torch.nn.functional as F
class GATv2Layer(nn.Module):
    def __init__(self, in_f, out_f):
        super().__init__()
        self.Wi = nn.Linear(in_f, out_f, bias=False)
        self.Wj = nn.Linear(in_f, out_f, bias=False)
        self.a = nn.Linear(out_f, 1, bias=False)
    def forward(self, x, adj):
        N = x.shape[0]
        hi = self.Wi(x).unsqueeze(1).expand(-1, N, -1)
        hj = self.Wj(x).unsqueeze(0).expand(N, -1, -1)
        e = self.a(F.leaky_relu(hi + hj)).squeeze(-1)
        attn = F.softmax(e.masked_fill(adj == 0, -1e9), dim=-1)
        return attn @ self.Wi(x)
x = torch.randn(5, 4)
adj = (torch.rand(5, 5) > 0.5).float()
gat = GATv2Layer(4, 8)
out = gat(x, adj)
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Imports", "explanation": "We import PyTorch, neural network modules, and functional operations for GATv2."},
            {"step_range": [3, 8], "title": "GATv2 Architecture", "explanation": "GATv2 fixes a limitation of the original GAT. In GATv1, attention is computed as a(concat(Wh_i, Wh_j)), which is equivalent to a static ranking of nodes. GATv2 uses a(LeakyReLU(W_i*h_i + W_j*h_j)), applying the nonlinearity BEFORE the attention vector, making attention truly dynamic -- different query nodes can rank keys differently."},
            {"step_range": [9, 12], "title": "Dynamic Attention Computation", "explanation": "Separate projections Wi and Wj are applied to source and target nodes. Their sum is passed through LeakyReLU BEFORE the linear attention vector a. This ensures the attention function is more expressive. The adjacency mask and softmax work the same as in GATv1. Inspect the attention matrix to see how different nodes attend differently to the same neighbors."},
            {"step_range": [13, 15], "title": "GATv2 Output", "explanation": "5 nodes with 4 features produce 5 nodes with 8 features. The key improvement: GATv2 can represent any attention function over nodes, while GATv1 is limited to a monotonic ranking. This matters when a node should attend strongly to certain neighbors in one context and different neighbors in another. Compare the architecture in the Computational Graph with the original GAT."},
        ],
    },
    "spec-capsule": {
        "title": "Capsule Networks",
        "description": "Vector outputs with dynamic routing -- capsules encode both presence and properties.",
        "category": "specialized",
        "estimated_minutes": 7,
        "prerequisites": ["vision-cnn-basics"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
def squash(x, dim=-1):
    sq_norm = (x ** 2).sum(dim=dim, keepdim=True)
    return (sq_norm / (1 + sq_norm)) * (x / (sq_norm.sqrt() + 1e-8))
x = torch.randn(4, 8, 16)
squashed = squash(x)
W = torch.randn(8, 16, 10, 32)
u_hat = torch.einsum('bij,ijkl->bikl', x, W)
b = torch.zeros(4, 8, 10)
c = torch.softmax(b, dim=-1)
s = torch.einsum('bin,binl->bnl', c, u_hat)
v = squash(s)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for capsule networks."},
            {"step_range": [2, 4], "title": "Squash Function", "explanation": "The squash function normalizes vectors so their length represents probability (0-1 range) while preserving direction. Short vectors get shrunk toward zero, long vectors get pushed toward unit length. This is the capsule analog of sigmoid -- it represents 'how likely this entity is present' as a vector norm. Inspect `squashed` -- norms should be between 0 and 1."},
            {"step_range": [5, 7], "title": "Vote Computation", "explanation": "8 input capsules (dim 16) vote for 10 output capsules (dim 32) via transformation matrices W. `torch.einsum` computes all 8x10 vote vectors efficiently. u_hat has shape (4, 8, 10, 32) -- each input capsule produces a 32-dim vote for each output capsule. These votes represent 'if I exist, here is where I predict each output capsule should be'."},
            {"step_range": [8, 11], "title": "Dynamic Routing", "explanation": "Routing coefficients c (initialized uniformly) determine how much each input capsule contributes to each output capsule. c is computed via softmax so each input capsule's votes sum to 1. The weighted sum s is squashed to get output capsules v. In full dynamic routing, c is iteratively refined: capsules whose votes agree with the output get stronger coupling. Inspect `v` -- shape (4, 10, 32), with norms representing presence probabilities."},
        ],
    },
    "spec-sketch-rnn": {
        "title": "Sketch-RNN: Drawing with VAEs",
        "description": "Encode and decode stroke sequences using a variational autoencoder with LSTM.",
        "category": "specialized",
        "estimated_minutes": 7,
        "prerequisites": ["seq-lstm"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
encoder = nn.LSTM(input_size=5, hidden_size=16, batch_first=True)
strokes = torch.randn(2, 10, 5)
_, (h, c) = encoder(strokes)
mu = nn.Linear(16, 8)(h.squeeze(0))
logvar = nn.Linear(16, 8)(h.squeeze(0))
std = torch.exp(0.5 * logvar)
z = mu + std * torch.randn_like(std)
decoder = nn.LSTM(input_size=13, hidden_size=16, batch_first=True)
dec_input = torch.cat([z.unsqueeze(1).expand(-1, 10, -1), strokes], dim=-1)
dec_out, _ = decoder(dec_input)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the Sketch-RNN architecture."},
            {"step_range": [2, 4], "title": "Encoding Strokes", "explanation": "An LSTM encoder processes 10-step stroke sequences. Each stroke has 5 features: (dx, dy, pen_down, pen_up, end_of_sketch). The encoder compresses the full drawing into a single hidden state h with 16 dimensions. We discard the output sequence and keep only the final state."},
            {"step_range": [5, 8], "title": "VAE Latent Space", "explanation": "The hidden state is mapped to mu (mean) and logvar (log variance) of a Gaussian distribution in 8D latent space. The reparameterization trick z = mu + std * noise allows backpropagation through the sampling. During generation, different z values produce different drawing styles. Inspect `mu` and `logvar` -- they define the latent distribution for each input drawing."},
            {"step_range": [9, 11], "title": "Decoding: Generating Strokes", "explanation": "The decoder LSTM takes z concatenated with each input stroke (8 + 5 = 13 features per step). z provides global drawing context while the stroke inputs provide autoregressive conditioning. The decoder output at each step predicts the next stroke's parameters. This teacher-forcing approach trains the model to complete drawings conditioned on the latent code."},
        ],
    },
    # ══════════════════════════════════════════════════════════
    # BATCH 2: REINFORCEMENT LEARNING
    # ══════════════════════════════════════════════════════════
    "rl-dqn": {
        "title": "DQN: Deep Q-Network",
        "description": "Learn to estimate action values with a neural network and a target network.",
        "category": "reinforcement-learning",
        "estimated_minutes": 7,
        "prerequisites": ["foundations-workflow"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class DQN(nn.Module):
    def __init__(self, state_dim, n_actions):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(state_dim, 32), nn.ReLU(), nn.Linear(32, n_actions))
    def forward(self, x):
        return self.net(x)
q_net = DQN(4, 2)
target_net = DQN(4, 2)
state = torch.randn(8, 4)
q_values = q_net(state)
actions = q_values.argmax(dim=1)
next_state = torch.randn(8, 4)
with torch.no_grad():
    target_q = target_net(next_state).max(dim=1).values
reward = torch.randn(8)
gamma = 0.99
target = reward + gamma * target_q
loss = nn.functional.mse_loss(q_values.gather(1, actions.unsqueeze(1)).squeeze(), target)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the Deep Q-Network."},
            {"step_range": [2, 6], "title": "Q-Network Architecture", "explanation": "DQN uses a neural network to estimate Q-values: Q(state, action) = expected future reward. The network maps 4-dimensional states to 2 action values. We create TWO identical networks: q_net (actively trained) and target_net (periodically synced, provides stable targets). This dual-network setup prevents unstable training oscillations."},
            {"step_range": [7, 10], "title": "Action Selection", "explanation": "Given 8 states, q_net outputs Q-values for both actions. `argmax(dim=1)` selects the action with the highest estimated value for each state (greedy policy). Inspect `q_values` shape (8, 2) and `actions` shape (8,). In practice, epsilon-greedy adds random exploration."},
            {"step_range": [11, 14], "title": "Computing TD Target", "explanation": "The target network evaluates next states with no_grad (no gradient flow). The TD target is: reward + gamma * max_a Q_target(next_state, a). gamma=0.99 discounts future rewards. This bootstrap estimate is what makes Q-learning work -- the network learns to predict its own future estimates."},
            {"step_range": [15, 17], "title": "DQN Loss", "explanation": "`q_values.gather` extracts the Q-value for the action actually taken. MSE loss between these and the TD targets drives the network to satisfy the Bellman equation. Inspect `loss` -- lower loss means Q-estimates are more consistent with observed rewards and future value estimates."},
        ],
    },
    "rl-ppo": {
        "title": "PPO: Proximal Policy Optimization",
        "description": "A stable policy gradient method with clipped objective for reliable training.",
        "category": "reinforcement-learning",
        "estimated_minutes": 7,
        "prerequisites": ["rl-dqn"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
import torch.nn.functional as F
class ActorCritic(nn.Module):
    def __init__(self, state_dim, n_actions):
        super().__init__()
        self.shared = nn.Sequential(nn.Linear(state_dim, 16), nn.ReLU())
        self.actor = nn.Linear(16, n_actions)
        self.critic = nn.Linear(16, 1)
    def forward(self, x):
        h = self.shared(x)
        return F.softmax(self.actor(h), dim=-1), self.critic(h)
model = ActorCritic(4, 2)
states = torch.randn(8, 4)
probs, values = model(states)
actions = torch.multinomial(probs, 1).squeeze()
old_probs = probs.detach()
advantages = torch.randn(8)
ratio = probs.gather(1, actions.unsqueeze(1)).squeeze() / old_probs.gather(1, actions.unsqueeze(1)).squeeze()
clip_ratio = torch.clamp(ratio, 0.8, 1.2)
policy_loss = -torch.min(ratio * advantages, clip_ratio * advantages).mean()
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Imports", "explanation": "We import PyTorch, neural network modules, and functional operations for PPO."},
            {"step_range": [3, 8], "title": "Actor-Critic Network", "explanation": "PPO uses an actor-critic architecture with shared features. The shared backbone (Linear(4,16)+ReLU) extracts state features. The actor head outputs action probabilities (policy), and the critic head outputs a single value estimate (state value). Sharing features is efficient and helps both heads learn useful representations."},
            {"step_range": [9, 12], "title": "Action Sampling and Policy", "explanation": "Given 8 states, the model outputs action probabilities and value estimates. Actions are sampled from the probability distribution (not argmax -- this enables exploration). `old_probs` saves the policy before the update for computing the importance sampling ratio."},
            {"step_range": [13, 16], "title": "PPO Clipped Objective", "explanation": "The ratio (new_prob / old_prob) measures how much the policy has changed. PPO clips this ratio to [0.8, 1.2] to prevent large policy updates that could destabilize training. The loss takes the minimum of clipped and unclipped objectives -- this conservative approach is what makes PPO so reliable. Inspect `ratio` and `clip_ratio` to see the clipping in action. Inspect `policy_loss` for the final loss value."},
        ],
    },
    # ══════════════════════════════════════════════════════════
    # BATCH 2: LLM
    # ══════════════════════════════════════════════════════════
    "llm-sampling": {
        "title": "LLM Sampling Strategies",
        "description": "Greedy, temperature, top-k, and nucleus (top-p) sampling for text generation.",
        "category": "llm",
        "estimated_minutes": 5,
        "prerequisites": ["tfm-gpt"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn.functional as F
logits = torch.randn(1, 50)
greedy = logits.argmax(dim=-1)
temp = 0.7
temp_probs = F.softmax(logits / temp, dim=-1)
temp_sample = torch.multinomial(temp_probs, 1)
k = 10
top_k_vals, top_k_idx = logits.topk(k, dim=-1)
top_k_probs = F.softmax(top_k_vals, dim=-1)
top_k_sample = top_k_idx.gather(-1, torch.multinomial(top_k_probs, 1))
sorted_probs, sorted_idx = F.softmax(logits, dim=-1).sort(descending=True)
cumsum = sorted_probs.cumsum(dim=-1)
mask = cumsum - sorted_probs > 0.9
sorted_probs[mask] = 0
nucleus_probs = sorted_probs / sorted_probs.sum()
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and functional operations for implementing sampling strategies."},
            {"step_range": [2, 3], "title": "Greedy Sampling", "explanation": "Logits are raw scores for 50 vocabulary tokens. Greedy sampling simply picks the highest-scoring token. This is deterministic and always produces the same output. Inspect `greedy` -- it is the index of the maximum logit. Greedy works for factual tasks but produces repetitive, boring text for creative tasks."},
            {"step_range": [4, 6], "title": "Temperature Sampling", "explanation": "Dividing logits by temperature T=0.7 before softmax sharpens the distribution (T<1 makes high-probability tokens more likely, T>1 makes the distribution more uniform). `torch.multinomial` randomly samples from the resulting distribution. Lower temperature = more focused/deterministic, higher = more random/creative. Inspect `temp_probs` to see the sharpened distribution."},
            {"step_range": [7, 10], "title": "Top-K Sampling", "explanation": "Only the top k=10 tokens are considered. `topk` extracts the 10 highest logits, softmax normalizes them, and multinomial samples from these 10 candidates. This prevents sampling very unlikely tokens (which can produce nonsense) while maintaining diversity among the top candidates."},
            {"step_range": [11, 15], "title": "Nucleus (Top-p) Sampling", "explanation": "Sort tokens by probability, compute cumulative sum, and keep only tokens whose cumulative probability is under p=0.9. This dynamically adjusts the number of candidates: when the model is confident, few tokens pass the threshold; when uncertain, more are included. Inspect `nucleus_probs` -- zeroed entries are excluded, and the remainder is renormalized. This is the most commonly used sampling method in modern LLMs."},
        ],
    },
    "llm-gpt-neox": {
        "title": "GPT-NeoX: Parallel Attention + FFN",
        "description": "Run attention and FFN in parallel instead of sequentially for faster training.",
        "category": "llm",
        "estimated_minutes": 7,
        "prerequisites": ["tfm-gpt"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class ParallelBlock(nn.Module):
    def __init__(self, d_model, nhead):
        super().__init__()
        self.ln = nn.LayerNorm(d_model)
        self.attn = nn.MultiheadAttention(d_model, nhead, batch_first=True)
        self.ffn = nn.Sequential(nn.Linear(d_model, d_model*4), nn.GELU(), nn.Linear(d_model*4, d_model))
    def forward(self, x):
        h = self.ln(x)
        a, _ = self.attn(h, h, h)
        f = self.ffn(h)
        return x + a + f
block = ParallelBlock(d_model=16, nhead=4)
x = torch.randn(2, 6, 16)
out = block(x)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the GPT-NeoX parallel block."},
            {"step_range": [2, 7], "title": "Parallel Block Architecture", "explanation": "The key innovation: attention and FFN run in PARALLEL on the same normalized input, rather than sequentially (attention -> norm -> FFN). Both branches share the same LayerNorm output h. The results are summed: x + attention(h) + ffn(h). This reduces training time by ~15% because the two heavy computations can overlap on GPU, and empirically performs just as well."},
            {"step_range": [8, 9], "title": "Input", "explanation": "Input x has shape (2, 6, 16): 2 sequences of 6 tokens with 16-dimensional embeddings. This is the same input format as standard transformer blocks."},
            {"step_range": [10, 11], "title": "Parallel Computation", "explanation": "Both attention and FFN receive the same normalized input and produce their outputs independently. The residual connection adds both to the original input. In the Computational Graph, notice the two parallel branches (attn and ffn) diverging from the shared LayerNorm output and merging via addition. This parallel structure is used in GPT-NeoX, GPT-J, and other open-source LLMs."},
        ],
    },
    "llm-generation": {
        "title": "Autoregressive Text Generation",
        "description": "Generate tokens one at a time, feeding each prediction back as input.",
        "category": "llm",
        "estimated_minutes": 5,
        "prerequisites": ["llm-sampling"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
import torch.nn.functional as F
vocab_size, d_model = 50, 16
embedding = nn.Embedding(vocab_size, d_model)
lm_head = nn.Linear(d_model, vocab_size)
layer = nn.TransformerEncoderLayer(d_model=d_model, nhead=4, dim_feedforward=32, batch_first=True)
tokens = torch.tensor([[1, 5, 3]])
for step in range(3):
    emb = embedding(tokens)
    out = layer(emb)
    logits = lm_head(out[:, -1, :])
    next_token = logits.argmax(dim=-1, keepdim=True)
    tokens = torch.cat([tokens, next_token], dim=1)
""",
        "annotations": [
            {"step_range": [0, 2], "title": "Imports", "explanation": "We import PyTorch, neural network modules, and functional operations for autoregressive generation."},
            {"step_range": [3, 7], "title": "Language Model Components", "explanation": "A minimal LM has: (1) embedding layer (token ID -> vector), (2) transformer layer (contextual processing), (3) language model head (vector -> vocabulary logits). The initial prompt is [1, 5, 3] -- three token IDs. The model will extend this sequence by predicting one token at a time."},
            {"step_range": [8, 14], "title": "Autoregressive Generation Loop", "explanation": "Each iteration: embed all tokens, run through the transformer, take the LAST position's output, predict the next token via argmax, and append it to the sequence. After step 1, tokens is [1,5,3,X]. After step 2, [1,5,3,X,Y]. After step 3, [1,5,3,X,Y,Z]. The sequence grows by one token per step."},
            {"step_range": [15, 23], "title": "Growing Context", "explanation": "Each step processes the full growing sequence, which is increasingly expensive. This is why KV-caching exists in production systems -- to avoid recomputing attention for previously processed tokens. Inspect `tokens` at the end to see the full generated sequence. The Computational Graph shows how each step depends on all previous tokens."},
        ],
    },
    "llm-finetuning": {
        "title": "LLM Fine-tuning with Adapters",
        "description": "Freeze the base model and train only a small adapter network.",
        "category": "llm",
        "estimated_minutes": 5,
        "prerequisites": ["llm-gpt-neox", "train-lora"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
pretrained = nn.Sequential(nn.Linear(16, 32), nn.ReLU(), nn.Linear(32, 16))
for p in pretrained.parameters():
    p.requires_grad = False
adapter = nn.Sequential(nn.Linear(16, 4), nn.ReLU(), nn.Linear(4, 16))
x = torch.randn(4, 16)
base_out = pretrained(x)
adapted = base_out + adapter(base_out)
loss = adapted.sum()
loss.backward()
frozen_grad = all(p.grad is None for p in pretrained.parameters())
adapter_grad = all(p.grad is not None for p in adapter.parameters())
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for adapter-based fine-tuning."},
            {"step_range": [2, 5], "title": "Frozen Base Model + Adapter", "explanation": "The pretrained model (16->32->16) has all parameters frozen. The adapter is a small bottleneck network (16->4->16) with only 4+4*16+16=148 trainable parameters vs. the base model's 16*32+32+32*16+16=1072 parameters. The adapter learns task-specific modifications while preserving the base model's general knowledge."},
            {"step_range": [6, 8], "title": "Adapter-Augmented Forward Pass", "explanation": "Data flows through the frozen base model, then the adapter adds a residual correction: adapted = base_out + adapter(base_out). This architecture lets the adapter learn task-specific adjustments. Inspect `base_out` and `adapted` -- the adapter modifies the representation while keeping the base computation intact."},
            {"step_range": [9, 12], "title": "Selective Gradient Flow", "explanation": "After backward(), `frozen_grad` is True (pretrained has no gradients) and `adapter_grad` is True (adapter has gradients). Only the adapter parameters will be updated by an optimizer. This is the core principle of parameter-efficient fine-tuning: adapt large models to new tasks by training only a small number of additional parameters. Check the Computational Graph to see where gradients stop at the frozen boundary."},
        ],
    },
    "llm-ponder": {
        "title": "PonderNet: Adaptive Computation",
        "description": "Let the network decide how many computation steps to take for each input.",
        "category": "llm",
        "estimated_minutes": 7,
        "prerequisites": ["tfm-encoder-decoder"],
        "source": "labml.ai",
        "code": """\
import torch
import torch.nn as nn
class PonderBlock(nn.Module):
    def __init__(self, d_model):
        super().__init__()
        self.layer = nn.Sequential(nn.Linear(d_model, d_model), nn.ReLU())
        self.halt = nn.Linear(d_model, 1)
    def forward(self, x, max_steps=5):
        cum_halt = torch.zeros(x.shape[0])
        outputs = torch.zeros_like(x)
        for step in range(max_steps):
            x = self.layer(x)
            p = torch.sigmoid(self.halt(x)).squeeze(-1)
            still_running = (cum_halt < 0.99).float()
            outputs = outputs + still_running.unsqueeze(-1) * x * p.unsqueeze(-1)
            cum_halt = cum_halt + p * still_running
        return outputs
block = PonderBlock(8)
x = torch.randn(4, 8)
out = block(x)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for the PonderNet adaptive computation module."},
            {"step_range": [2, 6], "title": "PonderBlock Architecture", "explanation": "PonderNet has a processing layer (Linear+ReLU) and a halting unit (Linear -> Sigmoid producing halt probability). The key idea: instead of a fixed number of layers, the network learns when to STOP computing for each input. Easy inputs halt early (fewer computation steps), hard inputs ponder longer. This is inspired by human thinking -- simple questions need less thought."},
            {"step_range": [7, 20], "title": "Adaptive Processing Loop", "explanation": "For up to max_steps=5 iterations: (1) process x through the layer, (2) compute halt probability p, (3) accumulate output weighted by p for still-running samples, (4) update cumulative halt. When cum_halt exceeds 0.99, a sample stops contributing. The output is a weighted sum of intermediate states, where weights are the halt probabilities. Each of the 4 input samples may halt at different steps."},
            {"step_range": [21, 35], "title": "PonderNet Output", "explanation": "Input (4, 8) produces output (4, 8). Each sample's output is a weighted combination of its processing at different depths. Inspect `cum_halt` to see how much computation budget was used per sample -- values near 1.0 mean the sample halted early. In the Computational Graph, notice the iterative structure with the halt decision at each step. PonderNet adds a regularization loss to encourage efficient computation."},
        ],
    },
    # ══════════════════════════════════════════════════════════
    # BATCH 2: PRODUCTION
    # ══════════════════════════════════════════════════════════
    "prod-modular": {
        "title": "Modular Training Code",
        "description": "Organize model, training step, and evaluation into reusable functions.",
        "category": "production",
        "estimated_minutes": 5,
        "prerequisites": ["foundations-workflow"],
        "source": "learnpytorch.io",
        "code": """\
import torch
import torch.nn as nn
class MLP(nn.Module):
    def __init__(self, in_f, hidden, out_f):
        super().__init__()
        self.layers = nn.Sequential(nn.Linear(in_f, hidden), nn.ReLU(), nn.Linear(hidden, out_f))
    def forward(self, x):
        return self.layers(x)
def train_step(model, X, y, loss_fn, optimizer):
    pred = model(X)
    loss = loss_fn(pred, y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    return loss.item()
model = MLP(4, 8, 2)
X = torch.randn(16, 4)
y = torch.randint(0, 2, (16,))
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters())
loss_val = train_step(model, X, y, loss_fn, optimizer)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for building modular training code."},
            {"step_range": [2, 5], "title": "Reusable Model Class", "explanation": "The MLP class takes input, hidden, and output dimensions as parameters, making it configurable. `nn.Sequential` chains the layers cleanly. This pattern lets you experiment with different architectures by changing constructor arguments rather than rewriting code. Good modular design makes debugging and experimentation much easier."},
            {"step_range": [6, 8], "title": "Training Step Function", "explanation": "The train_step function encapsulates the entire training iteration: forward pass, loss computation, gradient computation, and weight update. It returns the loss value for logging. By isolating this in a function, your training loop becomes a clean one-liner. This is the pattern used in production PyTorch code and frameworks like PyTorch Lightning."},
            {"step_range": [9, 14], "title": "Putting It Together", "explanation": "Create the model, data, loss function, and optimizer, then call train_step. Inspect `loss_val` in the Tensor Inspector -- it is a Python float (from .item()) suitable for logging. This modular structure makes it easy to add evaluation steps, learning rate scheduling, model checkpointing, and experiment tracking without cluttering the core training logic."},
        ],
    },
    "prod-experiments": {
        "title": "Experiment Tracking and Hyperparameter Search",
        "description": "Compare multiple configurations systematically and track results.",
        "category": "production",
        "estimated_minutes": 5,
        "prerequisites": ["foundations-workflow"],
        "source": "learnpytorch.io",
        "code": """\
import torch
import torch.nn as nn
configs = [{'lr': 0.01, 'hidden': 8}, {'lr': 0.001, 'hidden': 16}]
results = []
X = torch.randn(32, 4)
y = torch.randint(0, 2, (32,))
for cfg in configs:
    model = nn.Sequential(nn.Linear(4, cfg['hidden']), nn.ReLU(), nn.Linear(cfg['hidden'], 2))
    opt = torch.optim.Adam(model.parameters(), lr=cfg['lr'])
    for step in range(3):
        loss = nn.functional.cross_entropy(model(X), y)
        opt.zero_grad()
        loss.backward()
        opt.step()
    final_loss = nn.functional.cross_entropy(model(X), y).item()
    results.append({'config': cfg, 'loss': final_loss})
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for experiment tracking."},
            {"step_range": [2, 5], "title": "Experiment Setup", "explanation": "Two configurations are defined: (1) lr=0.01 with 8 hidden units, (2) lr=0.001 with 16 hidden units. The same dataset X (32 samples, 4 features) and labels y are used for both experiments, ensuring a fair comparison. This pattern scales to dozens of configs with grid search or random search."},
            {"step_range": [6, 22], "title": "Config 1: High LR, Small Model", "explanation": "The first experiment trains a model with 8 hidden units at lr=0.01 for 3 steps. The higher learning rate means faster initial progress but potentially less stability. After training, the final loss is recorded. Watch the loss decrease across the 3 training steps in the Tensor Inspector."},
            {"step_range": [23, 39], "title": "Config 2: Low LR, Larger Model", "explanation": "The second experiment uses 16 hidden units at lr=0.001. More parameters give the model more capacity, but the lower learning rate means slower convergence. The final loss may be higher after just 3 steps but could surpass config 1 with more training."},
            {"step_range": [40, 40], "title": "Results Comparison", "explanation": "The results list contains both configs and their final losses. In production, you would log these to TensorBoard, Weights & Biases, or MLflow for visualization. The best config can be selected based on validation loss. This systematic approach replaces ad-hoc tuning with reproducible experiments."},
        ],
    },
    "prod-paper-replicating": {
        "title": "Replicating a Paper: Attention Block",
        "description": "Build a standard transformer attention block from scratch, following the paper.",
        "category": "production",
        "estimated_minutes": 7,
        "prerequisites": ["foundations-workflow"],
        "source": "learnpytorch.io",
        "code": """\
import torch
import torch.nn as nn
class AttentionBlock(nn.Module):
    def __init__(self, d_model, nhead):
        super().__init__()
        self.attn = nn.MultiheadAttention(d_model, nhead, batch_first=True)
        self.norm = nn.LayerNorm(d_model)
        self.ffn = nn.Sequential(nn.Linear(d_model, d_model*4), nn.GELU(), nn.Linear(d_model*4, d_model))
        self.norm2 = nn.LayerNorm(d_model)
    def forward(self, x):
        a, _ = self.attn(x, x, x)
        x = self.norm(x + a)
        return self.norm2(x + self.ffn(x))
block = AttentionBlock(d_model=16, nhead=4)
x = torch.randn(2, 6, 16)
out = block(x)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules to replicate a standard attention block from a research paper."},
            {"step_range": [2, 7], "title": "Attention Block: Post-Norm Style", "explanation": "This implements the standard transformer block with post-layer normalization (as in the original 'Attention Is All You Need' paper). Components: multi-head self-attention, FFN with 4x expansion and GELU activation, two layer norms, and residual connections. When replicating papers, matching these architectural details exactly is critical for reproducing results."},
            {"step_range": [8, 9], "title": "Self-Attention + Residual + Norm", "explanation": "Self-attention (Q=K=V=x) computes contextual representations. The residual connection (x + a) preserves the original signal, and layer normalization stabilizes training. This 'attention -> add -> norm' pattern is the first half of every transformer block."},
            {"step_range": [10, 11], "title": "FFN + Residual + Norm", "explanation": "The FFN expands to 4x (16->64), applies GELU, and contracts back (64->16). Another residual + norm follows. Output shape is (2, 6, 16). When replicating papers, verify: (1) correct FFN ratio, (2) right activation function (GELU vs ReLU), (3) norm position (pre vs post), (4) bias terms. Check the Computational Graph to verify the block structure matches the paper's diagram."},
        ],
    },
    "prod-deployment": {
        "title": "Model Deployment: Eval Mode and JIT Tracing",
        "description": "Prepare a model for production with eval mode, no_grad, and TorchScript.",
        "category": "production",
        "estimated_minutes": 5,
        "prerequisites": ["prod-modular"],
        "source": "learnpytorch.io",
        "code": """\
import torch
import torch.nn as nn
model = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 2))
model.eval()
x = torch.randn(1, 4)
with torch.no_grad():
    pred = model(x)
    probs = torch.softmax(pred, dim=1)
    label = probs.argmax(dim=1)
traced = torch.jit.trace(model, x)
traced_pred = traced(x)
match = torch.equal(pred, traced_pred)
""",
        "annotations": [
            {"step_range": [0, 1], "title": "Imports", "explanation": "We import PyTorch and neural network modules for model deployment."},
            {"step_range": [2, 3], "title": "Model in Eval Mode", "explanation": "`model.eval()` switches the model to evaluation mode. This changes the behavior of layers like BatchNorm (uses running stats instead of batch stats) and Dropout (disabled). Always call eval() before inference. Forgetting this is a common bug that causes inconsistent predictions."},
            {"step_range": [4, 8], "title": "Inference with no_grad", "explanation": "`torch.no_grad()` disables gradient tracking, reducing memory usage and speeding up computation. The model outputs raw logits, softmax converts to probabilities, and argmax gives the predicted class. Inspect `probs` (sum to 1.0 per sample) and `label` (integer class index). In production, this is the core inference pipeline."},
            {"step_range": [9, 11], "title": "TorchScript: JIT Tracing", "explanation": "`torch.jit.trace` records the model's operations on a sample input and produces a TorchScript module. This compiled version can be saved, loaded without Python, and optimized for deployment. `match` verifies that the traced model produces identical output. TorchScript enables serving PyTorch models in C++, mobile apps, and production servers without a Python runtime."},
        ],
    },
}

LEGACY_TUTORIAL_SLUGS = {
    "intro-tensors",
    "understanding-autograd",
}

# Catalog slug aliases for the original 3 tutorials
TUTORIALS["foundations-tensors"] = TUTORIALS["intro-tensors"]
TUTORIALS["foundations-autograd"] = TUTORIALS["understanding-autograd"]

from app.data.promoted_tutorials import promote_json_tutorials

TUTORIALS = promote_json_tutorials(TUTORIALS)
