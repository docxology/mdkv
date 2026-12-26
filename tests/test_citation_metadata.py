"""Keep citation release fields aligned with the project release record."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _field(text: str, name: str) -> str:
    match = re.search(rf"^{re.escape(name)}:\s*\"?([^\"\n]+)\"?\s*$", text, re.MULTILINE)
    assert match, f"CITATION.cff lacks {name}"
    return match.group(1).strip()


def test_citation_version_and_date_match_release() -> None:
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    version = _field(citation, "version")
    released = _field(citation, "date-released")
    assert version == project["version"] == "0.12.0"
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert f"## [{version}] - {released}" in changelog
