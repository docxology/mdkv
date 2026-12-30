"""Check the development version and the separate software and paper archives."""

from __future__ import annotations

import json
import re
import tomllib
from datetime import date
from pathlib import Path

import yaml

from mdkv import __version__

ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def test_citation_matches_current_package_and_changelog() -> None:
    citation = yaml.safe_load(_read("CITATION.cff"))
    project = tomllib.loads(_read("pyproject.toml"))["project"]
    package, = (p for p in tomllib.loads(_read("uv.lock"))["package"] if p["name"] == "mdkv")
    version = citation["version"]
    assert version == project["version"] == package["version"] == __version__
    assert json.loads(_read("codemeta.json"))["version"] == version
    paper = yaml.safe_load(_read("docs/manuscript/config.yaml"))["paper"]
    assert paper["version"] == version
    changelog = _read("CHANGELOG.md").splitlines()
    if f"## [{version}] (planned)" in changelog:
        assert re.fullmatch(r"\d{4}\.\d{1,2}\.\d{1,2}(?:\.\d+)?", version)
        year, month, day = map(int, version.split(".")[:3])
        assert paper["date"] == date(year, month, day).isoformat()
        assert "date-released" not in citation and "doi" not in citation
    else:
        assert f"## [{version}] - {citation['date-released']}" in changelog


def test_archives_keep_their_own_dates_and_identities() -> None:
    citation = yaml.safe_load(_read("CITATION.cff"))
    record, = (r for r in citation["references"] if r["version"] == "0.12.0")
    assert record["date-released"] == "2026-11-08"
    assert record["commit"] == "1dbad9a7997a23a964a6479e9dde9bfec6c1acd1"
    assert "## [0.12.0] - 2026-11-08" in _read("CHANGELOG.md").splitlines()
    publication = yaml.safe_load(_read("docs/manuscript/config.yaml"))["publication"]
    archived = publication["archived_manuscript"]
    assert archived["doi"] == "10.5281/zenodo.16790555"
    assert archived["date"] == "2025-08-10"
    assert publication.get("doi") != archived["doi"]
