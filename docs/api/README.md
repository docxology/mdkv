# Python API guide

Import application-facing objects and functions from `mdkv`. The
[generated API reference](../api.rst) lists signatures and module-level details.
Use the [CLI guide](../cli.md) for the command-line entry point.

| Task | Public API |
| --- | --- |
| Create and validate a document | `MDKVDocument`, `Track`, `validate_document`, and `validate_track`. Both validators return a list of warning `ValidationIssue` objects on success and raise `ValidationError` for structural errors. |
| Read and write a container | `load_mdkv` loads a document. `save_mdkv` validates and atomically replaces the destination. `save_mdkv_incremental` also performs a full rewrite and returns whether the prior destination was a valid container. |
| Search tracks | `search_document` returns a list of `SearchMatch` records. Use `search_document_async` to iterate a page from a result offset. |
| Export and compare | `to_markdown` and `to_html` build reader views. `export_to_files` writes separate artifacts, `diff_documents` reports changes, and `compute_stats` summarizes a document. |
| Convert reader views | `to_pdf`, `to_epub`, and `to_docx` require Pandoc. |

See the [format guide](../format.md) for the ZIP envelope and YAML manifest.

## Custom track types

Register a new name in each Python process before constructing or loading
tracks of that type. The manifest stores the name. Registration and optional
content validators and heuristics belong to the process. Messages returned
by either callback become `WARN` issues.

```python
from mdkv import Track, register_track_type, validate_track

def check_reading_note(content: str) -> list[str]:
    return [] if content.startswith("## ") else ["Start the reading note with a heading."]

register_track_type("reading_note", validator=check_reading_note)
track = Track(
    track_id="chapter-note",
    track_type="reading_note",
    language="en",
    path="tracks/chapter-note.md",
    content="A note about the chapter.",
)
issues = validate_track(track)
assert [issue.message for issue in issues] == ["Start the reading note with a heading."]
```

Document validation still requires a `primary` track.

## Search results and pagination

Both search functions use Python regular expressions. The `track_types`
and `languages` filters combine, so a track has to match both supplied
filters. `None` omits a filter, and an empty iterable selects no tracks.
`case_insensitive=True` adds `re.IGNORECASE` to the supplied flags.

A `SearchMatch` contains the track ID, type, language, the `start` and
`end` character offsets of the match in the original track text, and an
`extract` with nearby text. Use `track.content[match.start:match.end]` for
the matched substring. A `limit` of zero yields no matches. The
asynchronous function's `offset` skips matches across eligible tracks
before the page is returned. Syntax errors raise `re.error`, a deadline
failure raises `TimeoutError`, and invalid pagination raises `ValueError`.

## Markdown, HTML, and file selection

All three export functions preserve the selected tracks' document order.
With `include_track_types=None`, `to_markdown` and `export_to_files`
select all tracks, and `to_html` selects the `primary` tracks. Pass a list
of types to select explicitly. An empty list excludes every track body.
Combined Markdown can prepend metadata with `metadata_header=True` and
uses informational attribution comments. `export_to_files` writes separate
UTF-8 Markdown files and returns the written paths in document order.
