"""Promote selected JSON-authored tutorials into the live app dataset."""

from __future__ import annotations

import json
import logging
from copy import deepcopy
from pathlib import Path
from typing import Any

from pytorch_tutor import Tracer


PROMOTED_JSON_TUTORIALS: dict[str, str] = {
    # First source-faithful migration from the richer labml-derived authoring layer.
    "tfm-multihead": "tutorials/transformers/tfm-mha.json",
}

JSON_TO_LIVE_SLUGS: dict[str, str] = {
    "tfm-mha": "tfm-multihead",
}

logger = logging.getLogger(__name__)


def promote_json_tutorials(legacy_tutorials: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Overlay selected JSON tutorials onto the live in-memory dataset."""
    tutorials = deepcopy(legacy_tutorials)

    for live_slug, rel_path in PROMOTED_JSON_TUTORIALS.items():
        tutorial_path = _repo_root() / rel_path
        if not tutorial_path.exists():
            logger.warning(
                "Skipping promoted tutorial '%s'; source file not found: %s",
                live_slug,
                tutorial_path,
            )
            continue
        payload = json.loads(tutorial_path.read_text())
        try:
            trace = Tracer(max_steps=500).execute(payload["code"])
        except Exception as exc:
            logger.warning(
                "Skipping promoted tutorial '%s'; tracer raised during startup validation: %s",
                live_slug,
                exc,
            )
            continue

        if trace.error is not None:
            logger.warning(
                "Skipping promoted tutorial '%s'; trace validation failed during startup: %s",
                live_slug,
                trace.error,
            )
            continue

        base = tutorials.get(live_slug, {})
        tutorials[live_slug] = {
            **base,
            "title": base.get("title", payload["title"]),
            "description": base.get("description", payload["description"]),
            "estimated_minutes": payload.get(
                "estimated_minutes", base.get("estimated_minutes", 5)
            ),
            "prerequisites": [
                JSON_TO_LIVE_SLUGS.get(prereq, prereq)
                for prereq in payload.get("prerequisites", base.get("prerequisites", []))
            ],
            "code": payload["code"],
            "annotations": _line_ranges_to_step_ranges(payload["annotations"], trace.steps),
            "track": payload.get("track", base.get("category")),
            "difficulty": payload.get("difficulty"),
            "key_concepts": payload.get("key_concepts", []),
            "learning_objectives": payload.get("learning_objectives", []),
            "trace_validated": True,
            "source_details": {
                "label": "labml.ai",
                "url": payload["source"]["url"],
                "repo": payload["source"]["repo"],
                "path": payload["source"]["path"],
                "paper_title": payload["source"].get("paper_title"),
                "paper_url": payload["source"].get("paper_url"),
            },
        }

    return tutorials


def _line_ranges_to_step_ranges(
    annotations: list[dict[str, Any]], trace_steps: list[Any]
) -> list[dict[str, Any]]:
    """Map line-based annotations from the authoring layer onto trace steps."""
    normalized: list[dict[str, Any]] = []

    for annotation in annotations:
        if "step_range" in annotation:
            start, end = annotation["step_range"]
        else:
            start, end = _step_range_for_line_range(
                annotation["line_range"][0],
                annotation["line_range"][1],
                trace_steps,
            )

        normalized.append(
            {
                "step_range": [start, end],
                "title": annotation["title"],
                "explanation": annotation["explanation"],
            }
        )

    return normalized


def _step_range_for_line_range(
    start_line: int, end_line: int, trace_steps: list[Any]
) -> tuple[int, int]:
    matching_steps = [
        step.step_id
        for step in trace_steps
        if start_line <= step.line_number <= end_line
    ]
    if not matching_steps:
        raise ValueError(
            f"Could not map line_range [{start_line}, {end_line}] to trace steps"
        )
    return matching_steps[0], matching_steps[-1]


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[4]
