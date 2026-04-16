# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Project Is

PyTorch Tutor — an interactive web tool inspired by Python Tutor that lets users write PyTorch code, step through execution line-by-line, and visualize tensor state, computational graphs, and training dynamics. 80 interactive tutorials across 11 learning tracks covering content from nn.labml.ai and learnpytorch.io.

## Development Setup

```bash
# Python venv (Python 3.10+ required, 3.13 recommended)
python3.13 -m venv .venv
source .venv/bin/activate

# Install trace engine + backend deps
pip install -e packages/trace-engine
pip install fastapi uvicorn sse-starlette httpx anyio pytest-anyio

# Frontend
cd packages/frontend && npm install
```

## Running

```bash
# Backend (from packages/backend/)
cd packages/backend
uvicorn app.main:app --port 8000 --reload

# Frontend (from packages/frontend/)
cd packages/frontend
npm run dev -- --port 5173
```

Frontend proxies `/api/*` to the backend at `localhost:8000` via vite.config.ts.

## Testing

```bash
# Trace engine tests (65 tests)
cd packages/trace-engine && pytest tests/ -v

# Backend API tests (~300 tests: API, catalog, tutorials, integration, content validation)
cd packages/backend && pytest tests/ -v

# Frontend type checking
cd packages/frontend && npx svelte-check --tsconfig ./tsconfig.json

# Run a single tutorial's content test
pytest tests/test_tutorial_content.py::test_tutorial_code_traces_without_error[tfm-attention] -v
```

## Architecture

### Three packages in `packages/`:

**trace-engine** (`pytorch_tutor` Python library) — the core:
- `tracer.py` — orchestrates execution: rewrites AST, runs code, collects trace steps
- `ast_rewriter.py` — transforms user code to insert `__pt_tracer__._checkpoint()` calls after each statement
- `tensor_capture.py` — captures tensor metadata (shape, dtype, stats, histogram) without storing full values for large tensors
- `graph_capture.py` — walks autograd `grad_fn` chain to serialize the computational graph as nodes+edges
- `schema.py` — dataclasses defining the ExecutionTrace JSON format

**backend** (FastAPI):
- `POST /execute` — receives code string, runs through Tracer, returns trace JSON
- `GET /examples` — 14 pre-built examples grouped by category
- `GET /tutorials` + `GET /tutorials/{slug}` — 80 guided tutorials with step-synced annotations
- `GET /catalog` — full curriculum: 11 tracks with tutorial metadata
- `GET /catalog/tracks/{id}` — single track detail
- `GET /catalog/stats` — implementation progress summary
- `app/data/catalog.py` — master catalog defining all 80 tutorials across 11 tracks
- `app/data/tutorials.py` — tutorial code + annotations (step_range synced to trace indices)

**frontend** (SvelteKit + Svelte 5 runes):
- Routes: `/` (landing), `/playground` (visualizer), `/learn` (curriculum map), `/learn/[track]` (track detail), `/tutorials` (list), `/tutorials/[slug]` (tutorial viewer)
- `lib/stores/trace.svelte.ts` — reactive store driving all panels via `currentStep`, includes play/pause
- `lib/stores/keyboard.svelte.ts` — global keyboard shortcuts (arrow keys, space, home/end)
- `lib/components/` — CodeEditor, StepControls, TensorInspector, CompGraph, NavHeader, ExamplePicker, TutorialPanel
- `lib/types/` — trace.ts, tutorial.ts, catalog.ts

### Content: 11 Learning Tracks

| Track | Tutorials | Source |
|-------|-----------|--------|
| PyTorch Foundations | 10 | learnpytorch.io |
| Computer Vision | 9 | both |
| Sequence Models | 4 | labml.ai |
| Transformers & Attention | 22 | labml.ai |
| GANs | 6 | labml.ai |
| Diffusion | 4 | labml.ai |
| Training Techniques | 10 | labml.ai |
| Specialized Architectures | 4 | labml.ai |
| Reinforcement Learning | 2 | labml.ai |
| LLM & Generation | 5 | labml.ai |
| Production | 4 | learnpytorch.io |

### Data Flow

User code → AST rewriter inserts checkpoints → execute rewritten code → at each checkpoint, capture tensor state + autograd graph → collect into ExecutionTrace → serialize to JSON → frontend renders synchronized panels driven by `currentStepIndex`.

### Key Design Decisions

- Tensor statistics (min/max/mean/std/histogram) captured instead of full values. Tensors under 100 elements get full values.
- Tutorial annotations use `step_range: [start, end]` mapped to trace step indices (not line numbers). Syncs explanations to visualization.
- Play/pause state lives in traceStore so keyboard shortcuts can access it.
- Catalog (`catalog.py`) is the master index; tutorials.py holds implementation. Adding a tutorial: add to both files.

## Conventions

- Frontend uses Svelte 5 runes mode (`$state`, `$derived`, `$effect`) — no legacy stores
- Trace schema changes must be mirrored in both `schema.py` and `lib/types/trace.ts`
- CSS uses custom properties defined in `app.css` (e.g. `--color-accent`, `--color-tensor`)
- Tailwind 4 via `@tailwindcss/vite` plugin
- New examples: add to `EXAMPLES` dict in `examples.py` with `category` field
- New tutorials: (1) write code, (2) run through tracer to get step indices, (3) add to `tutorials.py` with annotations, (4) add to `catalog.py`, (5) parametrized tests auto-validate
