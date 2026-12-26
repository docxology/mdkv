"""Functional checks for save/load/search/export on synthetic documents.

Timing is intentionally not asserted here: absolute wall-clock thresholds are
not correctness guarantees and make the default suite sensitive to runner load.
"""
from datetime import UTC, datetime
from pathlib import Path

from mdkv import (
    MDKVDocument,
    Track,
    compute_stats,
    load_mdkv,
    save_mdkv,
    search_document,
    to_markdown,
)


def _make_doc(num_tracks: int, content_size: int = 500) -> MDKVDocument:
    """Create a synthetic document with the given number of tracks."""
    doc = MDKVDocument(
        title="Benchmark Doc",
        authors=["Benchmark"],
        created=datetime.now(UTC),
    )
    doc.add_track(Track("primary", "primary", "en", "tracks/primary.md", "# Primary\n\n" + "x" * content_size))
    for i in range(1, num_tracks):
        content = f"# Track {i}\n\n" + "y" * content_size
        doc.add_track(Track(
            f"track-{i}", "commentary", None, f"tracks/track-{i}.md", content
        ))
    return doc


class TestBenchmarkSaveLoad:
    """Exercise save and load operations on larger documents."""

    def test_save_small_doc(self, tmp_path: Path):
        doc = _make_doc(5)
        path = tmp_path / "small.mdkv"
        save_mdkv(doc, path)
        assert path.exists()

    def test_save_medium_doc(self, tmp_path: Path):
        doc = _make_doc(50, content_size=2000)
        path = tmp_path / "medium.mdkv"
        save_mdkv(doc, path)
        assert path.exists()

    def test_load_small_doc(self, tmp_path: Path):
        doc = _make_doc(5)
        path = tmp_path / "small.mdkv"
        save_mdkv(doc, path)
        loaded = load_mdkv(path)
        assert len(loaded.tracks) == 5

    def test_load_medium_doc(self, tmp_path: Path):
        doc = _make_doc(50, content_size=2000)
        path = tmp_path / "medium.mdkv"
        save_mdkv(doc, path)
        loaded = load_mdkv(path)
        assert len(loaded.tracks) == 50

    def test_roundtrip_integrity(self, tmp_path: Path):
        """Verify that save+load preserves all track content."""
        doc = _make_doc(10, content_size=1000)
        path = tmp_path / "roundtrip.mdkv"
        save_mdkv(doc, path)
        loaded = load_mdkv(path)
        for tid in doc.track_ids:
            loaded_track = loaded.get_track(tid)
            original_track = doc.get_track(tid)
            assert loaded_track is not None
            assert original_track is not None
            assert loaded_track.content == original_track.content


class TestBenchmarkSearch:
    """Exercise search operations on larger documents."""

    def test_search_small_doc(self, tmp_path: Path):
        doc = _make_doc(5)
        path = tmp_path / "small.mdkv"
        save_mdkv(doc, path)
        loaded = load_mdkv(path)
        matches = search_document(loaded, pattern="x")
        assert len(matches) > 0

    def test_search_medium_doc(self, tmp_path: Path):
        doc = _make_doc(50, content_size=2000)
        path = tmp_path / "medium.mdkv"
        save_mdkv(doc, path)
        loaded = load_mdkv(path)
        matches = search_document(loaded, pattern="y", limit=10)
        assert len(matches) <= 10

    def test_search_no_matches(self, tmp_path: Path):
        doc = _make_doc(5)
        path = tmp_path / "small.mdkv"
        save_mdkv(doc, path)
        loaded = load_mdkv(path)
        matches = search_document(loaded, pattern="zzzznotfound")
        assert len(matches) == 0


class TestBenchmarkExport:
    """Exercise export and statistics operations on larger documents."""

    def test_export_markdown_small(self, tmp_path: Path):
        doc = _make_doc(5)
        md = to_markdown(doc)
        assert len(md) > 0

    def test_export_markdown_medium(self, tmp_path: Path):
        doc = _make_doc(50, content_size=2000)
        md = to_markdown(doc)
        assert len(md) > 0

    def test_stats_small(self, tmp_path: Path):
        doc = _make_doc(5)
        stats = compute_stats(doc)
        assert stats.track_count == 5
