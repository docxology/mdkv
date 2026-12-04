# MDKV services

[search.py](search.py) returns matches against document tracks, and
[export.py](export.py) composes Markdown and HTML or writes individual tracks.
[diff.py](diff.py) compares two models, and [stats.py](stats.py) summarizes one.
[pandoc_export.py](pandoc_export.py) handles native PDF, EPUB, and DOCX conversion
with installed Pandoc.

From the repository root, prepare the [locked environment](../../docs/verification.md)
and try filtering both search and Markdown export through the public Python API.

```sh
uv run --no-sync python - <<'PY'
from datetime import UTC, datetime
from mdkv import MDKVDocument, Track, search_document, to_markdown

document = MDKVDocument("Field notes", ["Example Author"], datetime.now(UTC))
document.add_track(Track("main", "primary", "en", "tracks/main.md", "A ridge marks the east trail."))
document.add_track(Track("notes", "commentary", "en", "tracks/notes.md", "The ridge appears on the map."))

matches = search_document(document, "ridge", track_types=["primary"])
assert [match.track_id for match in matches] == ["main"]
markdown = to_markdown(document, include_track_types=["primary"])
assert "A ridge marks the east trail." in markdown
assert "The ridge appears on the map." not in markdown
print(markdown)
PY
```

See the [API reference](../../docs/api.rst) for service signatures and
[AGENTS.md](AGENTS.md) for focused checks.
