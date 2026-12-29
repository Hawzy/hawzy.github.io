"""Locate the global agy-config skills directory for repository test suites."""
from __future__ import annotations

import os
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def resolve_skills_root(required: bool = True) -> Path | None:
    """Return the first existing skills directory, or skip tests when absent."""
    candidates: list[Path] = []
    env_dir = os.environ.get("AGY_SKILLS_DIR")
    if env_dir:
        candidates.append(Path(env_dir).expanduser())
    candidates.append(REPO_ROOT.parent / "agy-config" / "skills")
    candidates.append(Path.home() / ".gemini" / "config" / "skills")

    for cand in candidates:
        if cand.is_dir():
            return cand

    if required:
        raise unittest.SkipTest(
            "Global agy-config skills not found; set AGY_SKILLS_DIR"
        )
    return None
