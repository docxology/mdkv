"""Bundle provenance records source custody, not its own generated outputs."""
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml


@pytest.mark.parametrize("custody,expected_dirty", [("clean", False), ("dirty", True), ("unavailable", None)])
def test_bundle_records_pre_generation_source_custody(tmp_path: Path, custody: str, expected_dirty: bool | None):
    source_root = Path(__file__).resolve().parents[1]
    project = tmp_path / "owned-source-fixture"
    paper = project / "paper"
    paper.mkdir(parents=True)
    hooks = project / "empty-hooks"
    hooks.mkdir()
    builder = paper / "build_paper_bundle.py"
    shutil.copyfile(source_root / "paper/build_paper_bundle.py", builder)
    shutil.copyfile(source_root / "uv.lock", project / "uv.lock")
    manuscript = paper / "mdkv_paper.md"
    manuscript.write_text(
        "---\ntitle: Synthetic provenance fixture\nauthors: [Synthetic Author]\n"
        "created: 2026-01-01T00:00:00Z\n---\n# Synthetic body\n\n"
        "![Synthetic figure](figures/graphic.png)\n", encoding="utf-8",
    )
    figures = paper / "figures"
    figures.mkdir()
    (figures / "graphic.png").write_bytes(b"synthetic-figure")

    def git(*arguments: str) -> str:
        result = subprocess.run(
            ["git", "-c", f"core.hooksPath={hooks}", "-c", "commit.gpgsign=false",
             "-c", "user.name=MDKV test fixture", "-c", "user.email=fixture@example.invalid",
             *arguments], cwd=project, stdin=subprocess.DEVNULL, capture_output=True,
            text=True, check=True, timeout=30,
        )
        return result.stdout.strip()

    git("init", "--quiet", "--initial-branch=main", f"--template={hooks}")
    git("add", "paper", "uv.lock")
    git("commit", "--quiet", "-m", "Synthetic source fixture")
    commit = git("rev-parse", "HEAD")
    assert git("status", "--porcelain") == ""
    environment = dict(os.environ)
    if custody == "dirty":
        manuscript.write_text(manuscript.read_text(encoding="utf-8") + "Changed source.\n", encoding="utf-8")
    elif custody == "unavailable":
        environment["PATH"] = str(hooks)  # Real missing Git, not a mocked reader.
    result = subprocess.run(
        [sys.executable, str(builder), "--no-clone"], cwd=project, env=environment,
        stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    info = yaml.safe_load((paper / "_bundle/BUNDLE_INFO.yaml").read_text(encoding="utf-8"))
    assert info["builder_dirty"] is expected_dirty
    assert info["builder_commit"] == (None if custody == "unavailable" else commit)
    assert info["source_sha256"] == hashlib.sha256(manuscript.read_bytes()).hexdigest()
    assert (paper / "_bundle/figures/graphic.png").read_bytes() == b"synthetic-figure"
    track_text = (paper / "_bundle/tracks/primary.md").read_text(encoding="utf-8")
    assert "](../figures/graphic.png)" in track_text
    assert (paper / "_bundle/tracks" / "../figures/graphic.png").resolve().is_file()
    checksums = yaml.safe_load((paper / "_bundle/CHECKSUMS.yaml").read_text(encoding="utf-8"))
    assert checksums["_bundle/figures/graphic.png"] == hashlib.sha256(b"synthetic-figure").hexdigest()
    assert git("status", "--porcelain") != ""  # Generated outputs exist only after the observation.


def test_default_builder_uses_canonical_numbered_manuscript(tmp_path: Path):
    project = Path(__file__).resolve().parents[1]
    out = tmp_path / "paper.mdkv"
    bundle = tmp_path / "bundle"
    result = subprocess.run(
        [
            sys.executable, str(project / "paper/build_paper_bundle.py"),
            "--no-clone", "--out", str(out), "--bundle-dir", str(bundle),
        ],
        cwd=project, capture_output=True, text=True, check=False, timeout=60,
    )
    assert result.returncode == 0, result.stdout + result.stderr

    from mdkv import load_mdkv

    document = load_mdkv(out)
    assert "doi" not in document.metadata
    assert "[DOI:" not in document.tracks["primary"].content.split("\n## ", 1)[0]
    assert list(document.tracks) == ["primary", "references"]
    assert "Добро пожаловать" in document.tracks["primary"].content
    assert "欢迎" in document.tracks["primary"].content
    assert "[@matroska9559]" not in document.tracks["references"].content
    info = yaml.safe_load((bundle / "BUNDLE_INFO.yaml").read_text(encoding="utf-8"))
    assert info["source_markdown"] == "docs/manuscript/"
    assert info["cloned_commit"] is None

    checksums = yaml.safe_load((bundle / "CHECKSUMS.yaml").read_text(encoding="utf-8"))
    assert set(checksums) == {
        "paper.mdkv",
        "bundle/paper.md",
        "bundle/paper.html",
        "bundle/BUNDLE_INFO.yaml",
        "bundle/tracks/primary.md",
        "bundle/tracks/references.md",
        "bundle/figures/mdkv-graphical-abstract.png",
        "bundle/figures/mdkv-graphical-abstract.svg",
    }
    assert all(
        hashlib.sha256((tmp_path / path).read_bytes()).hexdigest() == digest
        for path, digest in checksums.items()
    )


def test_native_bundle_keeps_published_doi_but_rejects_mixed_states(tmp_path: Path):
    from paper.build_paper_bundle import _canonical_manuscript_text

    source = Path(__file__).resolve().parents[1] / "docs/manuscript/config.yaml"
    config = yaml.safe_load(source.read_text(encoding="utf-8"))
    record = config["publication"].pop("archived_manuscript")
    config["paper"].update(version=record["version"], date=record["date"])
    (tmp_path / "01_intro.md").write_text("# Intro\n", encoding="utf-8")
    target = tmp_path / "config.yaml"

    def render() -> str:
        target.write_text(yaml.safe_dump(config), encoding="utf-8")
        return _canonical_manuscript_text(tmp_path)

    config["publication"]["doi"] = record["doi"]
    with pytest.raises(ValueError, match="unreleased"):
        render()
    config["publication"].pop("release_status")
    _, header, body = render().split("---", 2)
    assert yaml.safe_load(header)["doi"] == record["doi"]
    assert f"[DOI: {record['doi']}](https://doi.org/{record['doi']})" in body
    config["publication"].pop("doi")
    with pytest.raises(ValueError, match="requires a current DOI"):
        render()
