# Usage: Installation, CLI, Python API and GUI

See the [CLI reference](cli.md), [Python API guide](api/README.md),
[verification guide](verification.md), and [publication guide](publication.md)
for the corresponding command, API, and build references. The
[local GUI and file access guide](security.md) describes where to run the editor.

## Install and run with uv

```bash
uv sync --locked --extra dev
uv run mdkv --help

# or use python -m
uv run python -m mdkv --help
```

## Create a document

```bash
uv run mdkv init --title "Doc" --author "You" --out doc.mdkv
uv run mdkv info doc.mdkv
uv run mdkv validate doc.mdkv
uv run mdkv export doc.mdkv > out.md
uv run mdkv export --html doc.mdkv > out.html
```

## Import from Markdown

```bash
uv run mdkv import README.md --out imported.mdkv --title "Imported" --author "You"
```

## CLI utilities

Use a disposable copy when trying commands that modify a document. The two
`add-track` examples use distinct IDs. Create the referenced Markdown files
before running the file-based examples.

```bash
# list tracks as JSON
uv run mdkv list-tracks doc.mdkv

# add a commentary track
uv run mdkv add-track doc.mdkv --id notes --type commentary --lang "" --content "Note"

# add a track from a file
uv run mdkv add-track doc.mdkv --id file-notes --type commentary --file notes.md

# remove a track
uv run mdkv remove-track doc.mdkv --id notes

# rename a track
uv run mdkv rename-track doc.mdkv --old-id notes --new-id annotations

# update track content
uv run mdkv update-track doc.mdkv --id primary --content "# Updated"
uv run mdkv update-track doc.mdkv --id primary --file updated.md

# export selected track types as Markdown
uv run mdkv export-tracks doc.mdkv --types primary,commentary

# export with YAML frontmatter
uv run mdkv export doc.mdkv --metadata-header > out.md

# diff two documents
uv run mdkv diff doc_v1.mdkv doc_v2.mdkv

# show statistics
uv run mdkv stats doc.mdkv

# case-insensitive search
uv run mdkv search doc.mdkv --pattern "hello" -i

# validate with JSON output (for CI/automation)
uv run mdkv validate doc.mdkv --json

# metadata operations
uv run mdkv set-meta doc.mdkv editor "Another"
uv run mdkv get-meta doc.mdkv editor

# show license information
uv run mdkv license
```

After a successful load, `validate --json` writes `{"ok":true,"issues":[...]}`
and exits 0 when validation succeeds, including when it returns warnings.
Each issue has `level`, `message`, and `track_id`. A validation failure
writes `{"ok":false,"error":"..."}` and exits 1. Archive-load failures are
reported by the CLI's load-error handler before validation starts.

## Python API examples

These examples cover common operations. Use the [Python API guide](api/README.md)
and [API reference](api.rst) for more of the package surface, including
track-type registration, history, converters, storage, and search.

```python
from datetime import datetime, timezone
from mdkv import (
  MDKVDocument, Track,
  save_mdkv, load_mdkv,
  validate_document,
  export_to_files,
  diff_documents, DiffResult,
  compute_stats, DocumentStats,
)

doc = MDKVDocument(title="T", authors=["A"], created=datetime.now(timezone.utc))
doc.add_track(Track("primary", "primary", "en", "tracks/primary.md", "# Title\n\nText"))
doc.list_languages()  # ["en"]

save_mdkv(doc, "doc.mdkv")
loaded = load_mdkv("doc.mdkv")
warnings = validate_document(loaded)

# access the track
track = loaded.get_track("primary")

# write each track to its own .md file
from pathlib import Path
written = export_to_files(loaded, Path("out_tracks"), include_track_types=["primary", "commentary"])

# remove the track after exporting it
removed = loaded.remove_track("primary")
```

### JSON serialization

```python
from mdkv import MDKVDocument, Track
from datetime import datetime, timezone

doc = MDKVDocument(title="T", authors=["A"], created=datetime.now(timezone.utc))
doc.add_track(Track("primary", "primary", "en", "tracks/primary.md", "# Hello"))

# serialize to dict (JSON-compatible)
data = doc.to_dict()
import json
print(json.dumps(data, indent=2))

# reconstruct from dict
restored = MDKVDocument.from_dict(data)
assert restored.title == doc.title
```

`get_track(id)` returns the track or `None`. `remove_track(id)` returns the
removed track and raises `KeyError` for a missing ID. `list_languages()`
returns the sorted distinct nonempty languages and `track_ids` follows
document order. The validation functions return warnings on success and
raise `ValidationError` for structural validation failures.

### Diff and stats

```python
from mdkv import diff_documents, compute_stats, load_mdkv

doc_a = load_mdkv("doc_v1.mdkv")
doc_b = load_mdkv("doc_v2.mdkv")

# Compare two documents
result = diff_documents(doc_a, doc_b)
if result.has_changes:
    print(result.to_dict())
else:
    print("Documents are identical")

# Compute statistics
stats = compute_stats(doc_a)
print(f"{stats.track_count} tracks, {stats.total_characters} chars, {stats.total_lines} lines")
print(f"Languages: {stats.languages}")
print(f"Track types: {stats.tracks_by_type}")

# Access track IDs as a list
print(f"Track IDs: {doc_a.track_ids}")

# Validate a single track
from mdkv import validate_track
test_track = Track("notes", "commentary", None, "tracks/notes.md", "Some notes")
issues = validate_track(test_track)
for issue in issues:
    print(f"{issue.level}: {issue.message}")

# With both IDs present in this example document, move an existing track.
if {"notes", "primary"} <= set(doc_a.track_ids):
    doc_a.move_track("notes", "primary")  # Immediately after primary
    doc_a.move_track("notes", None)  # First position
```

### From YAML definitions

From the source checkout, build YAML definitions into a separate directory.
The builder returns the generated paths in definition-filename order.

```python
from pathlib import Path
from mdkv.library import build_all_examples

built = build_all_examples(Path("library/definitions"), Path("example_output"))
```

In an installed build, `mdkv.library.example_definitions_dir()` returns a
readable resource directory. `load_example_document("example.yaml")` takes
the filename of an existing definition and returns a fresh editable
document in memory. Save it explicitly to create a local container.

## Logging & workflows

- Configure logging with `mdkv.common.configure_logging()`.
- See `examples/logged_workflow.py` for a logged workflow using a fresh `workflow_out-*` directory.

## GUI

Launch the local web GUI (two-pane editor/preview):

```bash
uv run mdkv gui --path doc.mdkv
# or with the convenience launcher
uv run python run_gui.py --path doc.mdkv
```

Bindings are limited to `127.0.0.1`, `localhost` or `::1`. File-selection APIs
run with the local user's access; this is not an authenticated multi-user server.

In the GUI preview toolbar, use checkboxes to toggle which tracks are shown:
- All: renders all tracks.
- Custom: uncheck All and select any combination of tracks; the preview updates live. Selecting none shows an empty preview.

The editor selects one canonical track through the editor dropdown, independently
of preview selection. Leading/trailing whitespace and literal header examples
remain track content; no combined-Markdown parser participates in saving.
Unchanged saves preserve stored line endings; edited textareas normalize them.
Switches and saves flush pending edits before changing tracks/documents.
The preview keeps a light paper canvas in either application theme, so the
isolated document's default black text remains readable.

### GUI REST API

Use these routes against the local GUI. JSON requests use
`Content-Type: application/json`. Most routes require an open document and
return HTTP 400 when no document is open. Status and library listing work
before opening a document. For ordinary creation, use simple IDs such as
`notes` or `draft_2`; new tracks derive `tracks/<id>.md` from the ID and
must satisfy the [container's track path rules](format.md). Existing-track
lookups use the literal stored ID, including dots, slashes, or Unicode;
URL-encode it in a query parameter. Existing track edits keep the stored
path. An unknown track returns HTTP 404 on lookup, update, delete, or
single-track validation.

| Method and path | Request and response |
| --- | --- |
| `GET /api/status` | Returns `loaded`, the current `path` or `null`, and the track IDs. |
| `GET /api/library` | Returns `files` with canonical YAML filenames and `library:<name>` IDs and paths. Listing generates no files. |
| `POST /api/open` | Send `{"path":"doc.mdkv"}` or a library handle as `path`. Returns `ok`, `title`, and track IDs. Missing files or library entries return HTTP 404. |
| `POST /api/save` | Omit the body to save to the current path, or send `{"path":"copy.mdkv"}` for Save As. Returns `{"ok":true}` and uses the saved path for later saves. With no current path, an omitted destination returns HTTP 400. |
| `GET /api/document` | Returns title, authors, version, creation time, and tracks with content. |
| `GET /api/document/json` | Returns the document's `to_dict()` representation, including metadata. |
| `POST /api/document` | Send any of `title`, `authors`, `version`, or `metadata`. An included metadata map replaces the previous map. Returns `{"ok":true}`. |
| `GET /api/tracks` | Returns ordered track rows with `id`, `type`, `language`, and `path`. |
| `GET /api/track` | Pass the `track_id` query parameter. Returns one track row with `content`. |
| `POST /api/track` | Send `id` with optional `type`, `language`, and `content`. Creates or updates a track. New tracks default to type `commentary`, null language, and empty content. Returns `{"ok":true}`. |
| `PUT /api/track` | Send `id` and the fields to update, for example `{"id":"notes","content":"Updated"}`. Updates only an existing track. Omitted fields keep their current values. Returns `{"ok":true}`. |
| `DELETE /api/track` | Pass the `track_id` query parameter. Removes that track and returns `{"ok":true}`. |
| `POST /api/move-track` | Send `track_id` and `after_id`; omit `after_id` or set it to `null` to move first. Returns `ok` and reordered `track_ids`. Missing track IDs return HTTP 404. |
| `POST /api/import` | Send a local Markdown `path` and a new `id`, optionally `type` and `language`. Reads UTF-8 and returns `ok` and `track_id`. A duplicate ID returns HTTP 400; a missing source file returns HTTP 404. |
| `POST /api/validate` | Validates the open document. See the response contract below. |
| `GET /api/validate-track` | Pass `track_id` to validate one track. Uses the same response contract. |
| `GET /api/render/html` | Returns HTML for primary tracks only. |
| `GET /api/render/markdown` | Returns a JSON object with `markdown`. |
| `GET /api/render/track_html` | Pass `track_id`. Returns HTML for one track, or HTTP 404 if absent. |
| `GET /api/render/all_html` | Returns HTML for all tracks in document order. |
| `POST /api/render/tracks_html` | Send `{"track_ids":["primary","notes"]}` to render matching tracks in document order. An empty list renders no tracks; omitting `track_ids` or passing `null` renders all. A value other than a list of strings or null returns HTTP 422. |
| `GET /api/search` | Pass `pattern` as a regular expression, with optional comma-separated `types` or `languages`, `case_insensitive` (default false), and `limit` (default 0, no caller-selected limit). The service ceiling is 10,000 matches. Returns `matches` with track ID, type, language, match offsets, and extract. Invalid or over-limit searches return HTTP 400, and deadline expiry returns HTTP 408. |
| `GET /api/stats` | Returns the document statistics mapping. |
| `POST /api/diff` | Send `{"path":"other.mdkv"}`. Returns the document difference mapping. |
| `GET /api/diff/view` | Pass the `other_path` query parameter. Returns an HTML comparison table. |

Validation returns HTTP 200 with `{"ok":true,"warnings":[...]}` on
success. Each warning has `level`, `message`, and `track_id`. A structural
validation failure also returns HTTP 200, with
`{"ok":false,"error":"..."}` and no warnings field. Inspect `ok` before
reading the result. The separate missing-document and missing-track HTTP
statuses still apply. Track create and update routes check request fields
and reject unsupported types with HTTP 400. Run the validation route
when you need full document or track validation.

Opening a library handle loads an editable document in memory with no
current path. Save As creates a local file. Normal editor changes and saves
leave the installed YAML definition intact.

To record a short demo (optional): see `examples/record_gui_demo.py`. If you have `ffmpeg` and ImageMagick, you can convert the recorded `.webm` to `.gif` for embedding.
