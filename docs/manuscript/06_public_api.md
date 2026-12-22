# Public API: Stable Imports and Compatibility Boundaries

The top‑level `mdkv` package re‑exports the public API to provide a stable surface:

- `MDKVDocument`, `Track`, `allowed_track_types`, `ValidationError`, `validate_document`, `validate_track`, `ValidationIssue`
- `search_document`, `search_document_async`, `SearchMatch`, `diff_documents`, `DiffResult`, `compute_stats`, `DocumentStats`
- `to_markdown`, `to_html`, `export_to_files`, `to_pdf`, `to_epub`, `to_docx`
- `save_mdkv`, `save_mdkv_incremental`, `load_mdkv`, `MDKVFormatError`, `TrackHistory`, `TrackVersion`
- `TrackTypeRegistry`, `register_track_type`, `get_registry`

This consolidation supports both script‑level usage and library integrations without deep import paths.

## JSON model conversion

`MDKVDocument.to_dict()` returns title, authors, an ISO-formatted creation
timestamp, version, metadata, and a track list with each track's ID, type,
language, path, and exact text inline. `MDKVDocument.from_dict()` reconstructs
those fields and adds tracks in list order. `Track.to_dict()` and
`Track.from_dict()` convert an individual track using the same fields.

```python
import json

from mdkv import MDKVDocument, load_mdkv

document = load_mdkv("paper/paper.mdkv")
encoded = json.dumps(document.to_dict())
restored = MDKVDocument.from_dict(json.loads(encoded))
assert restored.to_dict() == document.to_dict()
```

Run `mdkv export paper/paper.mdkv --format json` to emit the full mapping.
Adding `--types primary` emits a projection containing only primary tracks.
Use `MDKVDocument.from_dict()` in Python to reconstruct the model from the
decoded JSON and `validate_document()` to check document conformance. The
`mdkv import` command builds a document from Markdown.
