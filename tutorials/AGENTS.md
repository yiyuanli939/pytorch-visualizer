# AGENTS.md — How to use these tutorials

For AI subagents working in the PyTorch Tutor project. If you're answering a
question about a deep learning concept, generating example code, or extending
the curriculum — start here, not the labml.ai source.

## What's in this directory

- `README.md` — schema spec for the JSON tutorials
- `manifest.json` — index of every tutorial: `{slug, title, track, file, tags}`
- `<track>/<slug>.json` — one self-contained tutorial per concept

Every tutorial has a runnable PyTorch snippet (≤ 60 lines, CPU-only, synthetic
data) plus annotations explaining each block. They are derived from
[labmlai/annotated_deep_learning_paper_implementations](https://github.com/labmlai/annotated_deep_learning_paper_implementations).

## Query patterns

### "Find the tutorial about X"

Read `manifest.json`, grep on `tags`, `title`, or `track`:

```bash
# Find anything tagged "attention"
jq '.tutorials[] | select(.tags | index("attention"))' tutorials/manifest.json

# All tutorials in the diffusion track
jq '.tutorials[] | select(.track == "diffusion")' tutorials/manifest.json
```

Or read `manifest.json` directly with the Read tool — it's small enough.

### "Give me runnable code that demonstrates Y"

Open `tutorials/<track>/<slug>.json` and use the `code` field verbatim. It is
guaranteed to:
- Run on CPU with only `torch` installed
- Use synthetic data (no datasets, no network calls)
- Complete in under a second

### "Explain how Y works"

Read the tutorial's `key_concepts` for the bullet-point summary, then walk the
`annotations` array — each annotation describes a contiguous code block.
The `explanation` fields are written for insight, not restatement.

### "Find tutorials that build on Z"

Search `manifest.json` for tutorials with Z in their `prerequisites` field.
The prerequisite graph forms a learning DAG.

## Authoring rules (when extending)

If you are adding or modifying a tutorial:

1. **Schema:** Match `README.md` exactly. Required fields must be present.
2. **Code constraints:**
   - Self-contained, runnable as-is via `exec(json.load(open(<file>))['code'])`
   - Pure CPU — no `.cuda()`, `.to(device)`, `device='cuda'`
   - Tiny dimensions: batch ≤ 4, seq_len/spatial ≤ 16, hidden ≤ 64
   - Imports limited to: `torch`, `torch.nn`, `torch.nn.functional`, `math`
   - No file I/O, no network, no datasets, no external libs
   - Training loops: ≤ 5 iterations (demonstrate the *update*, not convergence)
3. **Annotations:**
   - 4–9 blocks, ordered by `line_range` (1-indexed)
   - Each `explanation`: 1–4 sentences, optimize for *insight*
   - Bad: "This line creates a tensor."
     Good: "Q, K, V share input — this is *self*-attention. The three
     projections let the model attend differently than it represents."
4. **Validate** before declaring done:
   ```bash
   ./.venv/bin/python -c "import json; exec(json.load(open('tutorials/<track>/<slug>.json'))['code'])"
   ```
5. **Update** `manifest.json` to include the new entry.

## Relationship to the rest of the project

These JSON files are an authoring/reference layer. They are NOT auto-loaded by
the FastAPI backend; the live app reads `packages/backend/app/data/tutorials.py`.

To promote a JSON tutorial into the live app:
1. Run its `code` through `packages/trace-engine` to get step indices
2. Convert `line_range` annotations to `step_range` based on those indices
3. Append to `tutorials.py` and `catalog.py`
4. The parametrized tests in `packages/backend/tests/test_tutorial_content.py`
   will validate it on the next pytest run

## Provenance

Each tutorial's `source` field links back to the originating labml.ai blob.
When a tutorial's content disagrees with the upstream source, trust the source
URL — labml.ai's annotated implementations are the authoritative reference.

The `generated_at` and `generated_by` fields record when/how each file was
created. If you regenerate, update both.
