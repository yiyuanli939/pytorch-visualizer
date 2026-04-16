"""Validates that all implemented tutorials run correctly and annotations are valid."""

import pytest
from httpx import AsyncClient

from pytorch_tutor import Tracer
from app.data.tutorials import TUTORIALS
from app.data.catalog import TRACKS


def get_implemented_slugs() -> list[str]:
    """Get all tutorial slugs marked as 'implemented' in the catalog."""
    slugs = []
    for track in TRACKS:
        for tut in track["tutorials"]:
            if tut["status"] == "implemented":
                slugs.append(tut["slug"])
    return slugs


IMPLEMENTED_SLUGS = get_implemented_slugs()


@pytest.mark.parametrize("slug", IMPLEMENTED_SLUGS)
def test_tutorial_code_traces_without_error(slug: str):
    """Every implemented tutorial's code must run through the tracer without errors."""
    assert slug in TUTORIALS, f"Tutorial '{slug}' marked as implemented in catalog but not in TUTORIALS dict"
    tracer = Tracer(max_steps=500)
    trace = tracer.execute(TUTORIALS[slug]["code"])
    assert trace.error is None, f"Tutorial '{slug}' errored: {trace.error}"
    assert trace.total_steps > 0, f"Tutorial '{slug}' produced 0 steps"


@pytest.mark.parametrize("slug", IMPLEMENTED_SLUGS)
def test_tutorial_annotations_have_valid_step_ranges(slug: str):
    """Every annotation's step_range must fall within the trace's actual step count."""
    assert slug in TUTORIALS, f"Tutorial '{slug}' not in TUTORIALS"
    tutorial = TUTORIALS[slug]

    tracer = Tracer(max_steps=500)
    trace = tracer.execute(tutorial["code"])
    max_step = trace.total_steps - 1

    for ann in tutorial["annotations"]:
        start, end = ann["step_range"]
        assert start >= 0, f"Tutorial '{slug}' annotation '{ann['title']}' has negative start: {start}"
        assert end >= start, f"Tutorial '{slug}' annotation '{ann['title']}' has end < start: {end} < {start}"
        assert end <= max_step, (
            f"Tutorial '{slug}' annotation '{ann['title']}' step_range [{start}, {end}] "
            f"exceeds max step {max_step}"
        )


@pytest.mark.parametrize("slug", IMPLEMENTED_SLUGS)
def test_tutorial_has_annotations(slug: str):
    """Every implemented tutorial must have at least 2 annotations."""
    assert slug in TUTORIALS
    tutorial = TUTORIALS[slug]
    assert len(tutorial["annotations"]) >= 2, (
        f"Tutorial '{slug}' has only {len(tutorial['annotations'])} annotations"
    )


def test_catalog_implemented_count():
    """Verify the expected number of implemented tutorials."""
    assert len(IMPLEMENTED_SLUGS) == 80, (
        f"Expected 80 implemented tutorials, got {len(IMPLEMENTED_SLUGS)}"
    )
