# MDKV Format: ZIP Envelope, Manifest and Track Files

A `.mdkv` file is a ZIP archive with two key elements:

- `manifest.yaml`: document metadata and an index of tracks
- `tracks/`: UTF-8 Markdown files (one file per track)

## Manifest schema

Top-level fields:

- `title`: string (required)
- `authors`: list[string] (required, at least one)
- `created`: ISO-8601 datetime string (required)
- `version`: string (optional, default `"0.1"`)
- `metadata`: object<string,string> (optional)
- `tracks`: list[Track] (optional, but a `primary` track is required for validity)

Track object fields:

- `track_id`: string (required, unique)
- `track_type`: string. Built-in values are `primary`, `translation`,
  `commentary`, `code`, `reference`, `media_ref`, and `revision`. Custom
  values must be registered in the current Python process.
- `language`: string or null (optional). BCP-47/ISO-639 suggested for linguistic tracks
- `path`: safe relative POSIX file path below `tracks/`; no empty/dot/parent/backslash/NUL components

### Example manifest

```yaml
# manifest.yaml
title: Example
authors: ["Author"]
created: 2025-01-01T00:00:00
version: "0.1"
metadata: {}
tracks:
  - track_id: primary
    track_type: primary
    language: en
    path: tracks/primary.md
  - track_id: notes
    track_type: commentary
    language: null
    path: tracks/notes.md
```

### Track files

Track contents are stored as Markdown files inside the archive, relative to `path` in the manifest:

- `tracks/primary.md`
- `tracks/notes.md`

Each file contains the UTF-8 Markdown for that track.

## Validation rules

If the structure passes, `validate_document(doc)` returns a list of warnings.
It raises `ValidationError` when it finds structural errors.

### ERROR-level (cause validation failure)

- `title` and `authors` must be present
- At least one track of `track_type: primary` must exist
- Track `path` must satisfy the relative `tracks/` path contract
- `track_type` must be built-in or explicitly registered in the current process
- Track paths must be unique (no two tracks share the same file path)

### WARN-level (informational, do not block)

- Track content is empty (whitespace-only)
- Code tracks (`track_type: code`) contain no fenced code blocks (```)
- Translation tracks (`track_type: translation`) have no language set
- A nonempty version falls outside `MAJOR.MINOR` or `MAJOR.MINOR.PATCH`, each
  optionally followed by `-` or `+` and at least one more character
- Multiple primary tracks exist (expected exactly 1)
- Reserved track_id values (`all`, `none`, `null`, `true`, `false`) — case-insensitive — may cause GUI or CLI confusion

### Single-track validation

`validate_track(track)` rechecks a single `Track` and raises
`ValidationError` if its structure is invalid or the argument is of another
type. A structurally valid track can return warnings for reserved IDs, empty
content, code without fences, translation without language, and messages from
registered content callbacks. Single-track validation is available from the
Python API and the GUI (`GET /api/validate-track?track_id=...`).

## Error handling

- `MDKVFormatError` is raised when loading a corrupt or structurally invalid `.mdkv` file
- `FileNotFoundError` is raised when the file does not exist
- `ValidationError` is raised when validation finds ERROR-level issues

## Round-trip export headers

Combined Markdown prefixes tracks with informational metadata comments. These
hints do not distinguish literal header-looking content and are not a reversible
interchange grammar. Use ZIP or JSON for lossless modeled-field/text roundtrips;
unknown fields/members, YAML presentation and ZIP attributes are not preserved.

```markdown
<!-- track:primary type:primary lang:en -->
# Title

<!-- track:notes type:commentary lang:None -->
Editorial notes here
```

These headers are informational; they are not required in individual track files within a `.mdkv` container.

## Metadata header

Markdown export with `metadata_header=True` prepends YAML frontmatter.

```yaml
---
title: Example
authors: [Author]
version: 0.1
created: 2025-01-01T00:00:00
---
```

HTML export normally returns a fragment. With `metadata_header=True`, it
returns a standalone document. The head contains the escaped title, one
author tag per author, version, creation time and additional metadata under
names prefixed with `mdkv:`. The body contains only the selected tracks,
rendered with raw HTML disabled.

## Structural loading versus editorial validity

Storage can load incomplete documents; call `validate_document` to enforce
nonempty title/authors and a primary track. Language tags are recommendations,
not BCP-47 syntax validation. Safe legacy scalar authors/metadata are normalized;
nested metadata values, duplicate keys/IDs/paths/members and YAML anchors/aliases
are rejected. See [security](security.md) for exact resource budgets.

Both save APIs revalidate mutable fields and atomically replace complete outputs.
`save_mdkv_incremental` is a full rewrite, not compressed-member reuse. Successful
roundtrips preserve supported model data and exact track text, not archive bytes.
