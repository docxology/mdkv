# MDKV storage

[io.py](io.py) reads and writes `.mdkv` containers. [schema.py](schema.py)
defines manifest fields and normalizes older scalar authors and metadata.
The [format guide](../../docs/format.md) defines the ZIP and YAML representation.

From the repository root, prepare the [locked environment](../../docs/verification.md)
and check a round trip through the public Python API.

```sh
uv run --no-sync python - <<'PY'
from datetime import UTC, datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from mdkv import MDKVDocument, Track, load_mdkv, save_mdkv

document = MDKVDocument("Field notes", ["Example Author"], datetime.now(UTC))
document.add_track(Track("main", "primary", "en", "tracks/main.md", "# Field notes\n"))
document.add_track(Track("notes", "commentary", None, "tracks/notes.md", "Trail opens in May.\n"))
document.set_metadata("project", "East trail")

with TemporaryDirectory() as folder:
    path = Path(folder) / "field-notes.mdkv"
    save_mdkv(document, path)
    restored = load_mdkv(path)
    assert restored.track_ids == ["main", "notes"]
    assert restored.to_dict() == document.to_dict()
    print(f"Read {restored.title!r} with tracks {restored.track_ids}")
PY
```

See [AGENTS.md](AGENTS.md) for tests and the [core guide](../core/README.md)
for in-memory document edits and editorial validation.
