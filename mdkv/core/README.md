# MDKV core

Follow [model.py](model.py) for track identity, order, and document edits.
[validate.py](validate.py) checks editorial requirements and reports warnings.
[registry.py](registry.py) supplies the supported track types, and
[history.py](history.py) provides standalone in-memory track versions.

From the repository root, prepare the [locked environment](../../docs/verification.md)
and try a track rename through the public Python API.

```sh
uv run --no-sync python - <<'PY'
from datetime import UTC, datetime
from mdkv import MDKVDocument, Track, validate_document

document = MDKVDocument("Notebook", ["Example Author"], datetime.now(UTC))
document.add_track(Track("draft", "primary", "en", "tracks/draft.md", "# Notebook"))
document.rename_track("draft", "main")
assert document.track_ids == ["main"]
assert document.tracks["main"].path == "tracks/main.md"
assert validate_document(document) == []
print(document.track_ids)
PY
```

The [API reference](../../docs/api.rst) lists public methods. The [format guide](../../docs/format.md)
covers the storage boundary. See [AGENTS.md](AGENTS.md) for focused checks.
