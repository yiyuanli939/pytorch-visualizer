# Tutorials — Agent-Consumable PyTorch Lessons

This directory contains JSON-formatted tutorials derived from
[labmlai/annotated_deep_learning_paper_implementations](https://github.com/labmlai/annotated_deep_learning_paper_implementations).

**Primary consumers:** AI subagents inside the PyTorch Tutor project. These files
exist so that another Claude instance can answer "how does layer norm work?" or
"give me runnable code that demonstrates RoPE attention" by reading a single
self-contained file rather than trawling the upstream repo.

## Directory layout

```
tutorials/
  README.md            this file — schema spec
  AGENTS.md            how subagents should query / use these
  manifest.json        index of every tutorial: slug, title, track, file
  <track>/
    <slug>.json        one tutorial per paper / concept
```

`<track>` mirrors the labml.ai top-level category names
(`transformers/`, `gan/`, `diffusion/`, `lora/`, etc.).

## Tutorial JSON schema

Every `<slug>.json` file conforms to this schema. Fields marked `(required)`
must be present; others may be `null` or omitted.

```jsonc
{
  // ── identity ─────────────────────────────────────────────────────
  "slug": "tfm-rope",                       // (required) unique kebab-case id
  "title": "Rotary Position Embeddings",    // (required) human title
  "description": "How RoPE encodes positions multiplicatively in attention.",
  "track": "transformers",                  // (required) labml.ai category
  "tags": ["attention", "positional-encoding", "transformer"],

  // ── upstream source ──────────────────────────────────────────────
  "source": {
    "repo": "labmlai/annotated_deep_learning_paper_implementations",
    "path": "labml_nn/transformers/rope/__init__.py",
    "url":  "https://github.com/labmlai/annotated_deep_learning_paper_implementations/blob/master/labml_nn/transformers/rope/__init__.py",
    "paper_title": "RoFormer: Enhanced Transformer with Rotary Position Embedding",
    "paper_url": "https://arxiv.org/abs/2104.09864"
  },

  // ── pedagogy ─────────────────────────────────────────────────────
  "estimated_minutes": 8,
  "difficulty": "intermediate",             // beginner | intermediate | advanced
  "prerequisites": ["tfm-mha", "tfm-positional-encoding"],
  "key_concepts": [
    "Rotation matrices applied to query/key vectors",
    "Relative position information without explicit position embeddings",
    "Compatibility with attention dot product"
  ],
  "learning_objectives": [
    "Implement rotary embeddings as complex-number rotations",
    "Apply RoPE to query and key tensors before attention",
    "Verify the rotated dot product depends only on relative position"
  ],

  // ── runnable lesson ──────────────────────────────────────────────
  "code": "import torch\nimport torch.nn as nn\n# ... self-contained, runnable ...",

  // step_range is OPTIONAL when generated outside the trace-engine.
  // Use line_range as a fallback (1-indexed line numbers in `code`).
  // If both are present, step_range wins for app consumption.
  "annotations": [
    {
      "line_range": [1, 4],
      "title": "Setup",
      "explanation": "Import torch and define dimensions. Head dim must be even for RoPE."
    },
    {
      "line_range": [5, 18],
      "title": "Building the rotation frequencies",
      "explanation": "..."
    }
  ],

  // ── for app integration (optional, can be filled by trace-engine pass) ──
  "step_annotations": null,                 // populated when run through tracer
  "trace_validated": false,

  // ── provenance ───────────────────────────────────────────────────
  "generated_by": "claude-opus-4-6",
  "generated_at": "2026-04-15",
  "schema_version": "1.0"
}
```

### Required vs optional

| Field                | Required | Notes                                      |
|----------------------|----------|--------------------------------------------|
| `slug`               | yes      | Globally unique across all tutorials       |
| `title`              | yes      | Display name                               |
| `track`              | yes      | One of the 28 labml.ai categories          |
| `description`        | yes      | One-sentence summary                       |
| `source.url`         | yes      | Direct link back to upstream code          |
| `code`               | yes      | Self-contained, runnable PyTorch snippet   |
| `annotations`        | yes      | At least one annotation block              |
| Everything else      | no       | Recommended but may be `null`              |

## Code conventions for the `code` field

- **Runnable as-is.** A subagent or the trace-engine should be able to
  `exec(code)` without needing missing imports or external data.
- **Synthetic data only.** Use `torch.randn`, `torch.arange`, etc. No file I/O,
  no network calls, no datasets that require download.
- **Small dimensions.** Batch ≤ 4, seq_len ≤ 16, hidden_dim ≤ 64. Fast to trace.
- **No training loops with > 5 iterations.** Demonstrate the *concept*, not
  convergence. Use 1–3 iterations max.
- **Pure CPU.** No `.cuda()`, no `.to(device)` calls.
- **No external libs.** Only `torch`, `torch.nn`, `torch.nn.functional`,
  `math`. The trace-engine has nothing else available.

## Annotation conventions

- Annotations describe a contiguous range of code lines (`line_range`) or
  trace steps (`step_range`).
- Order matters — annotations are read top-to-bottom by both humans and agents.
- Each `explanation` is 1–4 sentences. Optimize for *insight*, not restatement.
- Bad: "This line creates a tensor."
  Good: "Q, K, V share the same input — this is *self*-attention. The three
  projections let the model attend differently than it represents."

## How to add a new tutorial

1. Create `<track>/<slug>.json` matching the schema above.
2. Append an entry to `manifest.json`.
3. (Optional) Run through the trace-engine to populate `step_annotations` and
   set `trace_validated: true`.

See `AGENTS.md` for how subagents should query and consume these files.
