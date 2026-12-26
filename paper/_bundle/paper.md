---
title: 'MDKV: A Multitrack Markdown Container for Structured, Portable Documents'
author:
- Daniel Ari Friedman
authors:
- Daniel Ari Friedman
version: 0.12.0
created: '2025-08-10T00:00:00+00:00'
doi: 10.5281/zenodo.16790555
orcid: 0000-0001-6232-9096
email: daniel@activeinference.institute
date: '2025-08-10'
sha256_tracks/primary.md: af7003b94c9f91435970594abb66d47a921437d6f65ce6789b4ff65bb8fa7380
sha256_tracks/references.md: 83f533faf9849383aa59d042ae729bfc2501d2b25274be344494fe2c4bc64f0a
builder_repo_commit: 1ff53ac17aeab410124c21e631a03e5b4e892c24
---

<!-- MDKV: MDKV: A Multitrack Markdown Container for Structured, Portable Documents -->

<!-- track:primary type:primary lang:en -->


# MDKV: A Multitrack Markdown Container for Structured, Portable Documents

**Daniel Ari Friedman**  
[ORCID: 0000-0001-6232-9096](https://orcid.org/0000-0001-6232-9096)  
<daniel@activeinference.institute>  
2025-08-10  
[DOI: 10.5281/zenodo.16790555](https://doi.org/10.5281/zenodo.16790555)

## Abstract

Digital knowledge work often pairs a canonical text with translations, commentary, references, code examples, and revision notes. MDKV packages these layers in one portable ZIP archive containing a YAML manifest and UTF-8 Markdown tracks. The reference implementation provides a data model, validation, search, export, a CLI, and a local GUI. This paper describes the format, architecture, and round-trip behavior. It discusses design trade-offs and illustrates use cases with synthetic examples. Matroska provides a conceptual analogy for the container design. The project is maintained under the [Apache-2.0 license](https://www.apache.org/licenses/LICENSE-2.0).

The native build composes the numbered Markdown chapters into a validated MDKV container. The repository retains an earlier [archived container](https://github.com/docxology/mdkv/blob/de833874bf14d4dea8300e951bb6fda23c290b29/paper/paper.mdkv) and [publication exports](https://github.com/docxology/mdkv/tree/de833874bf14d4dea8300e951bb6fda23c290b29/paper/_bundle). The archived bundle metadata identifies the recorded source and build environment. The [publication guide](https://github.com/docxology/mdkv/blob/de833874bf14d4dea8300e951bb6fda23c290b29/docs/publication.md) describes how to build the current paper.

## Graphical Abstract: One Canonical Source, Accountable Views

![A three-step diagram shows a primary Markdown document, a ZIP/YAML MDKV container with seven parallel track types, and reader, reviewer, and archive views that select different tracks. A footer lists the reader, search, write, local GUI, and optional Pandoc components.](figures/mdkv-graphical-abstract.png)

The track choices illustrate a reader view with primary text and references, a reviewer view with added commentary, and an archive with all tracks. Fixed document inputs and renderer versions support stable text exports. ZIP timestamps can vary between builds.

## Introduction

Authoring, collaboration, and publishing workflows routinely involve a canonical text, translations, audience-specific commentary, references, code examples, and revision notes. These layers often change on different schedules. The central question is how to preserve a document’s conceptual unity while keeping its layers separately editable and selectable for rendering.

MDKV stores those layers in one ZIP container, with a YAML manifest and an independent Markdown file per track. Built-in names include `primary`, `translation`, `commentary`, `code`, `reference`, `media_ref`, and `revision`. An exporter can select tracks for a particular view. Reviewers can use ordinary text comparison tools on the extracted track files.

The design draws on the container ideas of an explicit manifest, independent tracks, and a defined round trip for modeled fields and track text. The reference implementation exposes a CLI and a local GUI. The discussion covers the model and validation rules, the separation of storage and services, synthetic use cases, and build metadata and checksums for the supplied publication artifacts.

## Background: Why Containerize Documents?

### Matroska (MKV): History and Technical Context

The [Matroska specification, RFC 9559](https://www.rfc-editor.org/rfc/rfc9559),
published in October 2024 by Steve Lhomme, Moritz Bunkus and Dave Rice, defines
an audiovisual container based on EBML. Its independently described tracks
provide a design analogy here, not evidence that a ZIP/YAML text format inherits
Matroska's streaming, recovery or interoperability properties.

MDKV does not implement Matroska or EBML. Historical adoption timelines are not
needed to establish the text-container design and are not evaluated in this work.

### MDKV and MKV: Orthogonal Domains, Shared Intuition

MDKV is not an MKV editor, wrapper, or derivative; it targets plaintext documents rather than multimedia. The similarity in names is intentional only insofar as both are “container‑centric” designs. MDKV borrows the intuition that many artifacts are multi‑track by nature, but it embraces a radically simpler substrate—[Markdown (CommonMark)](https://commonmark.org), [YAML](https://yaml.org/spec/), and [ZIP](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT)—to maximize openness, inspectability, and compatibility with standard tooling. Where MKV multiplexes time‑based streams, MDKV co‑packages logically distinct textual layers.

### Why a textual container (vs. multimedia/EPUB/PDF)

- **Keep primitives simple**: plain Markdown + YAML + ZIP are ubiquitous, inspectable, and durable; no custom binary framing.
- **Multi‑track authorship, not playback**: MDKV is for co‑authoring and distributing textual layers in parallel; it is not a media streaming format.
- **Ordered text exports**: With fixed document fields, track order, and
  renderer versions, text composition is deterministic. ZIP and build
  timestamps can vary. See [export and reproducibility](https://github.com/docxology/mdkv/blob/0155accb4d2e25d90cd8b4d1a484c5e8226b1f52/docs/manuscript/13_reproducibility.md).
- **Toolchain leverage**: `to_markdown()` emits a combined Markdown view
  in document order, with optional track-type selection and metadata
  frontmatter. Tools such as [Pandoc](https://pandoc.org) can consume the
  Markdown for rendering. The attribution comments do not define a
  lossless import format. See [search and export](https://github.com/docxology/mdkv/blob/0155accb4d2e25d90cd8b4d1a484c5e8226b1f52/docs/manuscript/10_search_export.md).
- **External media references**: A `media_ref` track holds text naming or
  linking media maintained elsewhere. The reference text lives in the
  container. Referencing an asset does not package it.
- **Reviewable text**: Exported per-track Markdown files can be inspected
  and diffed with ordinary text tools.
- **Explicit document fields**: `manifest.yaml` describes the document
  and its tracks, and each track has a text member in the archive.
  Document round trips preserve modeled fields and text. Unknown
  members, YAML presentation, and ZIP attributes are outside that
  contract. See the [format reference](https://github.com/docxology/mdkv/blob/0155accb4d2e25d90cd8b4d1a484c5e8226b1f52/docs/format.md).

## MDKV Concept and Format

### Container Layout: Manifest, Tracks and ZIP Envelope

An `.mdkv` file is a ZIP archive that contains:

- `manifest.yaml`: top‑level document metadata and an index of tracks
- `tracks/`: UTF‑8 Markdown files, one per track

Track text is CommonMark-compatible. The reference HTML renderer also enables pipe tables; arbitrary raw HTML is escaped. This is a renderer profile, not a new binary or media format.

### Manifest Schema: Required Fields and Track Index

Top‑level fields (required unless noted):

- `title`: string
- `authors`: list[string] (at least one)
- `created`: ISO‑8601 datetime string
- `version`: string (optional; default "0.1")
- `metadata`: object<string,string> (optional)
- `tracks`: list[Track] (optional at the schema level, but at least one `primary` track is required by validation)

Track object fields:

- `track_id`: string (unique within the document)
- `track_type`: string. Built-in values are `primary`, `translation`,
  `commentary`, `code`, `reference`, `media_ref`, and `revision`. Custom
  values must be registered in the current Python process.
- `language`: string or null (BCP‑47/ISO‑639 recommended for linguistic content)
- `path`: a relative POSIX path below `tracks/`, without empty, dot, parent, backslash or NUL components; paths SHOULD end with `.md`.

Example manifest:

```yaml
title: Example
authors: ["Author"]
created: 2025-01-01T00:00:00Z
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

#### Specification at a glance

Field overview:

| Field | Type | Required | Notes |
|---|---|---|---|
| `title` | string | yes | Document title |
| `authors` | list[string] | yes | At least one author |
| `created` | ISO‑8601 string | yes | UTC recommended |
| `version` | string | no | Default "0.1" |
| `metadata` | map[string,string] | no | Freeform key/value pairs |
| `tracks` | list[Track] | schema‑optional | Validation requires at least one `primary` |

Track descriptor overview:

| Field | Type | Required | Notes |
|---|---|---|---|
| `track_id` | string | yes | Unique within the document |
| `track_type` | string | yes | Built-in name or custom name registered in the current process |
| `language` | string or null | no | BCP‑47 recommended for linguistic tracks |
| `path` | string | yes | Must start with `tracks/` |

### Multi‑track example (manifest + track bodies)

Below is a compact, realistic multi‑track container using several track types side‑by‑side. This illustrates how translations, commentary, code listings, references, media references, and revisions live next to the canonical `primary` track.

Manifest:

```yaml
title: Product Onboarding Guide
authors: ["Tech Docs Team"]
created: 2025-06-01T12:00:00Z
version: "0.1"
metadata:
  audience: "customer, internal"
tracks:
  - track_id: primary
    track_type: primary
    language: en
    path: tracks/primary.md
  - track_id: ru
    track_type: translation
    language: ru
    path: tracks/ru.md
  - track_id: zh
    track_type: translation
    language: zh
    path: tracks/zh.md
  - track_id: commentary
    track_type: commentary
    language: null
    path: tracks/commentary.md
  - track_id: snippets
    track_type: code
    language: null
    path: tracks/snippets.md
  - track_id: refs
    track_type: reference
    language: null
    path: tracks/refs.md
  - track_id: media
    track_type: media_ref
    language: null
    path: tracks/media.md
  - track_id: release_notes
    track_type: revision
    language: null
    path: tracks/release_notes.md
```

Track bodies (excerpts):

````markdown
<!-- track:primary type:primary lang:en -->
# Welcome
Follow these steps to get started.

<!-- track:ru type:translation lang:ru -->
# Добро пожаловать
Выполните следующие шаги, чтобы начать.

<!-- track:zh type:translation lang:zh -->
# 欢迎
请按照以下步骤开始。

<!-- track:commentary type:commentary lang:None -->
Editors: confirm screenshots match v1.3 UI before release.

<!-- track:snippets type:code lang:None -->
```bash
uv run mdkv init --title "Guide" --author "Docs" --out guide.mdkv
```

<!-- track:refs type:reference lang:None -->
- Quickstart video: media:gui_demo.webm
- Markdown spec: https://commonmark.org

<!-- track:media type:media_ref lang:None -->
assets/gui_demo.webm  # external file shipped alongside exported package

<!-- track:release_notes type:revision lang:None -->
- 2025-06-15: Updated step 2 for new sign‑in flow.
````

Combined exports concatenate track bodies in manifest order with informational attribution headers. Literal header-like content is not escaped into a reversible framing protocol.

### The Paper as a Reproducible MDKV Bundle

Use `paper/build_paper_bundle.sh --no-clone` to package the numbered
manuscript. This canonical build emits both `primary` and `references`.
The hand-authored example below shows a minimal primary-only container.

1) Create `manifest.yaml` with at least one primary track and metadata:

```yaml
title: "MDKV: A Multitrack Markdown Container for Structured, Portable Documents"
authors: ["Daniel Ari Friedman"]
created: 2025-08-10T00:00:00Z
version: "0.1"
metadata:
  doi: "10.5281/zenodo.16790555"
  orcid: "0000-0001-6232-9096"
  contact: "daniel@activeinference.institute"
tracks:
  - track_id: primary
    track_type: primary
    language: en
    path: tracks/primary.md
```

Place the authored body in `tracks/primary.md`; a ZIP may use implicit `tracks/`
prefixes rather than an explicit directory entry. The owning bundle builder
validates metadata and content, emits current exports and records their provenance.

CLI (linked): see [CLI guide](https://github.com/docxology/mdkv/blob/main/docs/cli.md). Minimal sequence:

```bash
uv run mdkv init --title "MDKV Paper" --author "Daniel Ari Friedman" --out paper.mdkv
uv run mdkv update-track paper.mdkv --id primary --file docs/manuscript/02_introduction.md
uv run mdkv set-meta paper.mdkv doi 10.5281/zenodo.16790555
uv run mdkv validate paper.mdkv
uv run mdkv info paper.mdkv
```

### Validation Rules: Structural and Editorial

MDKV’s base validator enforces:

- Presence of `title`, `authors`, and at least one `primary` track
- Track `path` begins with `tracks/`
- `track_type` is a built-in name or is registered in the current process
- `track_id` is non‑empty and unique
- `language` is a string or null; BCP-47 is recommended, not syntactically enforced

The validator raises `ValidationError` for structural errors and returns
editorial warnings when the structure passes. For version strings it accepts
`MAJOR.MINOR` and `MAJOR.MINOR.PATCH`, each with an optional suffix beginning
with `-` or `+` and at least one more character. Other nonempty versions warn. The
manifest stores the track type name. Custom type registration and optional
warning callbacks belong to the application process.

Implementation note: the reference validator checks for the presence of a track whose `track_type` is `primary` (`mdkv/core/validate.py`), matching the rule above rather than requiring the specific id `primary`.

### Informational Export Headers: Attribution Without a Parser

Combined Markdown includes a comment encoding track metadata. These are attribution hints, not a lossless reconstruction grammar; ZIP/JSON are the structured interchange paths. Native PDF/EPUB/DOCX conversion composes the selected body plus allowlisted frontmatter directly, so these comments do not become visible publication text:

```markdown
<!-- track:primary type:primary lang:en -->
Title

<!-- track:notes type:commentary lang:None -->
Editorial notes here
```

### Normative Container Requirements (Conformance)

The MDKV container is defined by the following MUST/SHOULD requirements:

- A conforming `.mdkv` MUST be a ZIP archive with one unambiguous root `manifest.yaml` and indexed UTF-8 track members under `tracks/` (directory entries may be implicit).
- Editorial conformance requires a nonempty title, nonempty author list and at least one primary-type track. Structural loading is deliberately separate and can load incomplete documents for editing.
- Each descriptor MUST contain a unique nonempty `track_id`, registered `track_type` and safe relative `path`. `language` is optional and defaults to null. The metadata map contains string values, with documented safe scalar normalization.
- At least one track with `track_type: primary` MUST be present.
- Combined Markdown exports use informational comment headers. They do not define a conforming lossless import protocol.
- Implementations SHOULD preserve field ordering in `manifest.yaml` for human readability, though ordering is not semantically significant.
- Implementations SHOULD emit UTF‑8 for all track files and SHOULD NOT assume line ending conventions beyond standard text processing.

### Conformance Levels

- Core Conformance: satisfies all MUST requirements above and passes validation.
- Extended presentation: selective export by track type and GUI preview by track ID. Language filtering is implemented for search, not as a direct export parameter.

### Design Principles: Durable Primitives and Explicit Layers

- Simplicity first: rely on ubiquitous primitives (ZIP, YAML, Markdown) to maximize longevity and inspectability.
- Separation of concerns: keep tracks orthogonal; orchestrate at export time rather than embedding format‑specific directives into bodies.
- Round-trip fidelity: ZIP and JSON serialization preserve modeled document fields and exact track text. Combined Markdown headers are informational, not an unambiguous lossless interchange grammar.
- Deterministic composition: identical manifests and track sets produce identical exports to support reproducible publishing.
- Extensibility: add tracks and exporters without changing the core model or on‑disk layout.

### Limitations of the format

- **No encryption or signing baked in**: use external tools for security (see Security and provenance guidance).
- **Not an execution environment**: `code` tracks are listings, not runnable notebooks; execution belongs to downstream systems.
- **No enforced cross‑track alignment**: paragraph‑level alignment between tracks is a convention, not a rule.
- **Binary assets live outside**: large media is referenced via `media_ref` instead of embedded to keep bundles lean and editable.
- **No cross‑doc linking semantics**: references across containers are conventional; not part of the base spec.
- **Time semantics are shallow**: `created` is recorded; versioning/history are external concerns.

## Software Architecture: Thin Orchestration over a Typed Core

MDKV follows a thin‑orchestrator, modular architecture:

- `mdkv.core`: data model and validation
- `mdkv.storage`: persistence (read/write `.mdkv`)
- `mdkv.services`: search and export utilities
- `mdkv.cli`: CLI entry points and subcommands

This separation enables stable public APIs, testable modules, and straightforward extension.

### Core Model (`mdkv.core`)

The core defines two primary classes:

- `Track`: a single Markdown track with `track_id`, `track_type`, `language`, `path`, `content`, and invariant checks (valid type, non‑empty id, `path` under `tracks/`).
- `MDKVDocument`: an in‑memory aggregate with metadata (`title`, `authors`, `created`, `version`, and `metadata` map) and a mapping `track_id → Track`. It provides helpers for adding/removing tracks, renaming, content updates, language listing, and metadata set/get/remove.
- Track constructors and mutation helpers enforce structural checks; mutable dataclasses are revalidated at save/explicit validation boundaries. Storage safety and editorial validity are separate contracts.

The core also surfaces `allowed_track_types()` and validation types (`ValidationError`, `ValidationIssue`).

### Storage (`mdkv.storage`)

ZIP + YAML persistence:

- `save_mdkv(doc, output_path)`: write tracks under `tracks/` and emit `manifest.yaml` from the document.
- `load_mdkv(input_path)`: parse the manifest and reconstruct the document, loading each track’s content.

The manifest lists metadata and track descriptors; bodies remain discrete files for transparency and editability.

### Services (`mdkv.services`)

Services operate over `MDKVDocument` instances without owning container I/O:

- Search: `search_document()` and `search_document_async()` use stdlib `re` with optional track-type and language filters. Both allow up to 10,000 returned results and raise `TimeoutError` when the compile and matching budget expires. The async API also accepts an `offset` for pagination.
- Export: composition of multi‑track Markdown via `to_markdown()`, primary‑track HTML via `to_html()` using [markdown‑it‑py](https://github.com/executablebooks/markdown-it-py), and per‑track files via `export_to_files()`.
- Native conversion: optional Pandoc PDF/EPUB/DOCX export uses the selected track bodies. With a metadata header enabled, the converter includes core document fields and keeps only `date` and `lang` from the custom metadata map. The assembled input contains no generated track-attribution comments.
- Comparison and statistics: structured `diff_documents()` results and textual `compute_stats()` counts; neither is an empirical benchmark.
- Export determinism: order is manifest‑driven; fixed inputs and renderer versions give identical text, while ZIP bytes and generation timestamps may differ.

### CLI (`mdkv.cli`)

Thin orchestrators for: init, info, validate, track ops, search, export, metadata, and GUI. Commands call module APIs directly for testability and minimal command‑layer logic.

### GUI (`mdkv.gui`)

The local GUI has a canonical single-track editor and independent preview checkboxes.
`GET /api/track?track_id=...` returns the track's `id`, `type`, `language`,
`path` and `content`. `PUT /api/track` takes the existing track's `id`
and changed fields such as `content`. Both return HTTP 404 for an unknown ID.
`POST /api/render/tracks_html` takes a JSON `track_ids` array and returns
HTML in document order. An empty array gives an empty preview, and omitting
the field renders every track. `GET /api/render/markdown` returns the
combined presentation export in a JSON `markdown` field.

The browser queues pending edits before track or document switches and saves.
The server shares the loaded document across clients, and its save route uses
the same storage writer as the CLI.

### Architecture Map and Source Pointers

- Layers and responsibilities: see [architecture guide](https://github.com/docxology/mdkv/blob/main/docs/architecture.md) (built locally with Sphinx; there is no hosted docs site).
- Core model: [core model](https://github.com/docxology/mdkv/blob/main/mdkv/core/model.py) defines `Track`, `MDKVDocument`, and invariants; re‑exported via [package entry point](https://github.com/docxology/mdkv/blob/main/mdkv/__init__.py).
- Storage: [container storage implementation](https://github.com/docxology/mdkv/blob/main/mdkv/storage/io.py) implements `save_mdkv` and `load_mdkv` (ZIP + YAML manifest and `tracks/`).
- Services: export in [export service](https://github.com/docxology/mdkv/blob/main/mdkv/services/export.py) (`to_markdown`, `to_html`, `export_to_files`); search in [search service](https://github.com/docxology/mdkv/blob/main/mdkv/services/search.py). Both are re‑exported at the top‑level package for a stable public API.
- Native export: [Pandoc input assembly](https://github.com/docxology/mdkv/blob/30f125f1e47f2b35a1da0da902e4528a232a2fdb/mdkv/services/pandoc_export.py) defines the track and metadata selection.
- CLI: [CLI implementation](https://github.com/docxology/mdkv/blob/main/mdkv/cli/main.py) surfaces subcommands (init, info, validate, track ops, search, export, gui).
- GUI backend: [GUI server](https://github.com/docxology/mdkv/blob/main/mdkv/gui/server.py) provides `POST /api/render/tracks_html` for subset rendering; the operation queue and preview selection are implemented by [the browser script](https://github.com/docxology/mdkv/blob/30f125f1e47f2b35a1da0da902e4528a232a2fdb/mdkv/gui/static/main.js).

Data flow summary (see also the repository `README.md` and docs pages):

- Authoring: create or load an `MDKVDocument`, add tracks; validate.
- Persistence: `save_mdkv` writes `tracks/` and `manifest.yaml` into a `.mdkv` ZIP; `load_mdkv` reconstructs.
- Services: `search_document` filters/matches; `to_markdown` and `to_html` export views; `export_to_files` writes per‑track files. For end‑to‑end CLI usage, see [CLI guide](https://github.com/docxology/mdkv/blob/main/docs/cli.md).

## Public API: Stable Imports and Compatibility Boundaries

The top‑level `mdkv` package re‑exports the public API to provide a stable surface:

- `MDKVDocument`, `Track`, `allowed_track_types`, `ValidationError`, `validate_document`, `validate_track`, `ValidationIssue`
- `search_document`, `search_document_async`, `SearchMatch`, `diff_documents`, `DiffResult`, `compute_stats`, `DocumentStats`
- `to_markdown`, `to_html`, `export_to_files`, `to_pdf`, `to_epub`, `to_docx`
- `save_mdkv`, `save_mdkv_incremental`, `load_mdkv`, `MDKVFormatError`, `TrackHistory`, `TrackVersion`
- `TrackTypeRegistry`, `register_track_type`, `get_registry`

This consolidation supports both script‑level usage and library integrations without deep import paths.

### JSON model conversion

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

## Usage: CLI, Python API and GUI Workflows

### Quickstart

```bash
# use an existing uv installation; no installer is run by the builder
# from repo root
uv sync --locked --extra dev
uv run pytest -q
uv run mdkv --help
```

### Create, Inspect, Validate

`init` writes a document with an initial English `primary` track. `info`
prints JSON by default. Use `info --format table` for a human-readable
summary or `list-tracks` for a JSON track list.

```bash
uv run mdkv init --title "Doc" --author "You" --out doc.mdkv
uv run mdkv info doc.mdkv
uv run mdkv validate doc.mdkv --json
```

For a loaded document, validation emits `ok: true` and an `issues` list
when the checks pass with or without warnings. A validation error emits
`ok: false` and an `error` message and exits with status 1. See
[validation rules](https://github.com/docxology/mdkv/blob/main/docs/manuscript/09_validation.md) for the checks this command applies.

### Track Operations

```bash
uv run mdkv list-tracks doc.mdkv
uv run mdkv add-track doc.mdkv --id notes --type commentary --lang "" --content "Note"
uv run mdkv rename-track doc.mdkv --old-id notes --new-id commentary
printf 'Updated note\n' > note.md
uv run mdkv update-track doc.mdkv --id commentary --file note.md
```

`add-track` and `update-track` accept inline `--content` or a UTF-8
`--file`. When both are given the command reads the file. An empty
`--lang` on `add-track` leaves the language unset.

### Export and GUI

```bash
# export selected track types to Markdown
uv run mdkv export-tracks doc.mdkv --types primary,commentary > exported.md

# export all primary tracks as HTML
uv run mdkv export --html doc.mdkv > primary.html

# launch GUI
uv run mdkv gui --path doc.mdkv
```

Without a type filter, Markdown export includes every track in document
order and HTML export includes primary tracks in document order. See
[search and export](https://github.com/docxology/mdkv/blob/main/docs/manuscript/10_search_export.md) for selection examples.

### Programmatic Export

```python
from pathlib import Path
from datetime import datetime, timezone
from mdkv import MDKVDocument, Track, export_to_files, to_markdown, save_mdkv, validate_document

# write selected tracks as individual .md files
doc = MDKVDocument(title="Doc", authors=["You"], created=datetime.now(timezone.utc), version="0.1")
doc.add_track(Track(track_id="primary", track_type="primary", language="en", path="tracks/primary.md", content="# Hello\n"))

# Validation returns warnings and raises ValidationError for document errors.
validate_document(doc)
save_mdkv(doc, Path("doc.mdkv"))
export_to_files(doc, Path("out_tracks"), include_track_types=["primary", "commentary"])

# Combined Markdown with an explicit track-type selection.
combined_md = to_markdown(doc, include_track_types=["primary"])
Path("combined.md").write_text(combined_md, encoding="utf-8")
```

### End‑to‑end: create a multi‑track paper

```bash
# 1) Initialize
uv run mdkv init --title "Paper" --author "Author" --out paper.mdkv

# 2) Add tracks
uv run mdkv add-track paper.mdkv --id ru --type translation --lang ru --content $'# Резюме\n...'
uv run mdkv add-track paper.mdkv --id zh --type translation --lang zh --content $'# 摘要\n...'
uv run mdkv add-track paper.mdkv --id commentary --type commentary --content "Editors: tighten abstract."
uv run mdkv add-track paper.mdkv --id code --type code --content '```bash
uv run pytest -q
```'
uv run mdkv add-track paper.mdkv --id refs --type reference --content "- CommonMark: https://commonmark.org"
uv run mdkv add-track paper.mdkv --id media --type media_ref --content "docs/_static/gui_demo.webm"
uv run mdkv add-track paper.mdkv --id revisions --type revision --content "- 2025-08-10: camera‑ready edits"

# 3) Inspect and validate
uv run mdkv list-tracks paper.mdkv | jq .
uv run mdkv validate paper.mdkv

# 4) Search (only Russian translations for TODO/FIXME)
uv run mdkv search paper.mdkv --pattern "TODO|FIXME" --types translation --languages ru | jq .

# 5) Export views
uv run mdkv export-tracks paper.mdkv --types primary,translation > combined.md
uv run mdkv export --html paper.mdkv > primary.html
```

## Data Model: Semantics of Tracks

MDKV’s track taxonomy encodes common document layers:

- `primary`: canonical content intended for publication and primary consumption.
- `translation`: language alternatives to `primary`, preserving structure but adapting language and, where necessary, locale.
- `commentary`: editorial guidance; excluded by default from HTML, but included by default in unfiltered combined Markdown. Public Markdown should explicitly select `--types primary`.
- `code`: code listings and examples that remain synchronized with the narrative; not intended as executed notebooks.
- `reference`: citations and reference lists, metadata‑heavy but typically orthogonal to `primary` structure.
- `media_ref`: references to external media (figures, videos) that are managed outside the container but linked textually.
- `revision`: review notes and change summaries; useful for governance, release notes, and compliance trails.

Semantically, MDKV treats tracks as parallel layers; it does not prescribe alignment at paragraph or section granularity. Alignment strategies (e.g., anchor conventions) can be layered atop the format by convention when needed.

## Validation, Integrity and Resource Bounds

The reference implementation enforces the baseline document rules with `validate_document`. It reports messages returned by custom track callbacks as editorial warnings. Document-wide profiles for policies such as translation coverage or required references are future work. Applications that need those policies enforce them separately. Appendix C shows the bundle metadata and checksums emitted by the paper builder.

### Common format and validation errors

- **Missing `primary` track**: Add at least one `primary` track; ensure `track_type: primary`.
- **Invalid track `path`**: Use a safe relative POSIX path under `tracks/` that satisfies the format chapter’s path rules. Include the referenced file in the container.
- **Unknown `track_type`**: Choose a track type listed in the data model, or one registered by your application.
- **Empty `authors`**: Provide at least one author string.
- **Malformed `created`**: Use ISO‑8601 (e.g., `2025-08-10T00:00:00Z`).
- **Duplicate `track_id`**: Ensure each `track_id` is unique; rename or remove conflicts.

When changing a track’s type, update any export filters that should continue selecting that track.

## Search and Export: Exact Matching, Bounded Output

Regex search across selected tracks and languages enables cross‑cutting queries (e.g., beta‑flagged commentary in Spanish). With fixed document fields, track order and renderer versions, text exports are deterministic.

- Multi‑track Markdown: concatenates track bodies with informational attribution headers and supports filtering by track type.
- HTML: renders every `primary` track in document order by default. Pass `--types` to select other track types.
- File export: writes track contents to discrete `.md` files for downstream pipelines.

Using the multi-track `paper.mdkv` from the usage example, search the Russian
translation for its heading and export the primary and translation tracks. Patterns use
Python's regular expression syntax, and results report character offsets in
the original track text. The CLI writes a JSON list with the track ID, type,
language, offsets, and surrounding extract for each match. An invalid pattern
or a search deadline failure reports an error and exits with status 1.

```sh
uv run mdkv search paper.mdkv --pattern 'Резюме' --types translation --languages ru --limit 10
uv run mdkv export paper.mdkv --html --types primary,translation > translated.html
```

In Python, pass the filters by name to
`mdkv.search_document(doc, pattern, track_types=["translation"], languages=["ru"], limit=10)`.
The call returns a list of `SearchMatch` records. Invalid regex syntax raises
`re.error`. A deadline failure raises `TimeoutError`. For a page starting after
the first matching records, use `search_document_async` with `offset` and `limit`.

Combined export headers assist human attribution; they are not reversible identifiers for arbitrary bodies. Native conversion uses restricted Pandoc defaults; PDF requires trusted source and an existing engine.

## Implementation Notes: Runtime, Packaging and Testing

- Python 3.11+; dataclasses and type hints; explicit naming.
- Packaging: public API re‑exports; CLI entry point `mdkv`.
- Dependencies: YAML, ZIP (std lib), Markdown renderer for HTML export.
- Tests: cover CLI, services, model invariants, and storage round‑trip.

## Use Cases: From Localization to Audit Trails

### Multilingual publishing and localization

- Goal: ship a single canonical text to multiple locales without forking.
- Tracks: `primary` (en), `translation` (ru, zh, …).
- Flow: author primary/translation tracks and search by language. To export a locale, select the corresponding tracks in a document view before type-filtered export; there is no direct language-export parameter.
- Intended benefit: organizing locale variants without requiring separate repositories. This has not been empirically compared with branching workflows.
- Notes: reserve `track_id` values for ISO language tags where possible (e.g., `ru`, `zh-Hans`).

### Layered collaboration, review, and stakeholder tailoring

- Goal: separate canonical narrative from internal commentary and change rationale.
- Tracks: `commentary`, `revision` alongside `primary`.
- Flow: reviewers annotate in `commentary`; change summaries accrue in `revision`; public exports omit commentary; internal exports include it for audit and coaching.
- Benefit: clean public artifacts with rich internal discourse and governance trails.
- Notes: treat `revision` as append‑only; include date stamps for traceability.

### Developer documentation with synchronized code listings

- Goal: keep examples synced with docs and ship channel‑specific bundles.
- Tracks: `code` for listings; optional `media_ref` for demos.
- Flow: update code listings in `code`; search across `code` and `primary` for API drift; export code‑only bundles for IDE extensions and full docs for websites.
- Benefit: reduces drift between narrative and examples; supports tailored distribution.
- Notes: pair `code` listings with tested snippets in CI; consider tangling to source when appropriate.

### Scholarly and technical writing with curated references

- Goal: bundle narrative with references and domain annotations.
- Tracks: `reference` for citations/bibliography; optional `commentary` for reviewer notes.
- Flow: maintain references in `reference`; export tight submissions without commentary; archive complete `.mdkv` with all layers for reproducibility.
- Benefit: transparent, reproducible artifacts while enabling audience‑specific exports.
- Notes: adopt a citation style within `reference` tracks and keep DOIs/URLs explicit.

### Governance, compliance, and audit trails

- Goal: capture intent and decision history without imposing a VCS workflow on recipients.
- Tracks: `revision` for change logs; document `metadata` fields for release info.
- Flow: record rationale per release in `revision`; embed DOI, version, or policy IDs in `metadata`; export for auditors or regulators with selected layers.
- Benefit: lightweight provenance and traceability without heavy infrastructure.
- Notes: use checksums/signatures described in Appendix C to support integrity attestations.

### Product, policy, and dual‑audience documentation

- Goal: publish the same canonical content to internal and external audiences.
- Tracks: `commentary` (internal notes), `reference` (appendices), `media_ref` (assets).
- Flow: export public bundles from `primary` only; export internal bundles with commentary and references for onboarding/support teams.
- Benefit: single source of truth with audience‑appropriate views.
- Notes: mark internal commentary with a prefix (e.g., `INTERNAL:`) to aid filtering.

### Digital archiving and long‑term preservation

- Goal: store durable, inspectable artifacts that migrate across tools.
- Tracks: all, with emphasis on `manifest.yaml` readability.
- Flow: write `.mdkv` for archives; include checksums and optional signatures; consumers can inspect and transform with standard tooling.
- Benefit: longevity and portability via ubiquitous primitives (ZIP, YAML, Markdown).
- Notes: include `BUNDLE_INFO.yaml` with source commit metadata when available.

## Implications for Governance and Reproducibility

- Governance: Revision tracks and metadata can record editorial intent and review structure.
- Reproducibility: Fixed inputs and renderer versions support deterministic text exports, and the manifest records the document version.
- Interoperability: ubiquitous primitives (ZIP, YAML, Markdown).
- Editing: Separate tracks let collaborators compare language versions and commentary independently.
- Extensibility: add track types/exporters without core changes.
- Supply-chain clarity: explicit manifests, source hashes and runtime records make a specific bundle auditable; deterministic text composition is not a byte-reproducible build certification.

### Licensing and community

- **License**: Apache‑2.0. See [LICENSE](https://github.com/docxology/mdkv/blob/main/LICENSE) in the repository.
- **Source & issues**: development and issue tracking on the [GitHub repository](https://github.com/docxology/mdkv).
- **Contributions**: small, focused pull requests preferred; tests and docs alongside changes.

### Security and Privacy Considerations

- `.mdkv` bundles are not encrypted; sensitive content SHOULD be managed with appropriate transport and storage controls (e.g., encryption at rest, signed artifacts).
- `metadata` may contain personally identifiable information; producers SHOULD minimize PII and consumers SHOULD handle metadata under applicable policies.
- Track headers in exported Markdown are informational; avoid embedding secrets in headers or comments.
- Validation is minimal by design; distributors SHOULD layer additional checks where provenance and integrity are critical (e.g., checksums, signatures).

### Evidence and limitations of this methods description

The examples in this paper and `library/definitions/` are authored synthetic
demonstrations, not empirical datasets. This work reports no user study,
comparative benchmark, empirical validation of an active-inference model, or
measured improvement in governance, collaboration, cognition or merge-conflict rates. The use-case
benefits are design motivations and hypotheses, not experimental findings.

The [verification guide](https://github.com/docxology/mdkv/blob/main/docs/verification.md)
describes the tracked CI jobs and their runtime requirements. For the 0.12.0
implementation described here, use the [versioned source revision](https://github.com/docxology/mdkv/commit/1dbad9a7997a23a964a6479e9dde9bfec6c1acd1)
and its [passing CI run](https://github.com/docxology/mdkv/actions/runs/42513537263). That run
records two successful jobs, `build-test-docs` and
`minimum-supported-python`. The December 22, 2026 readback of the
[GitHub releases](https://github.com/docxology/mdkv/releases) and
[tags](https://github.com/docxology/mdkv/tags) found no v0.12.0 entry.
The latest listed GitHub release in that readback was
[v0.10.0](https://github.com/docxology/mdkv/releases/tag/v0.10.0).

The bundle metadata
in Appendix C records the specific builder revision, inputs, and package versions
used for a paper build. Statement coverage measures executed statements.
The repository's [security model](https://github.com/docxology/mdkv/blob/main/docs/security.md#threat-model)
describes the supported defensive boundaries. Its [implementation and verification evidence](https://github.com/docxology/mdkv/blob/main/docs/security.md#implementation-and-verification-evidence)
links the storage, search, export and GUI code with examples of project regression
checks. The linked CI receipt records the project's checks for the separately
identified 0.12.0 source revision. The paper bundle records the inputs to a separate
publication build.
History helpers are standalone in-memory objects; MDKV does not automatically
persist edits as revision history. Unknown ZIP members and unknown manifest keys
are not preserved by model-based save/load roundtrips.

### Cryptographic provenance and signing

- Manifest and track checksums: producers MAY compute SHA‑256 (or stronger) digests for each file and include them in `metadata` for integrity verification after transport.
- Container signing: producers MAY sign the `.mdkv` archive (e.g., using minisign or GPG) and distribute the signature alongside the artifact. Consumers SHOULD verify signatures prior to ingest in security‑sensitive contexts.
- Reproducibility scope: fixed document fields, track order and renderer versions give deterministic text exports. ZIP timestamps and bundle generation timestamps are not byte-reproducible build guarantees; published checksums verify the particular supplied artifacts, not independent rebuild identity.
- Threat model notes: code tracks are not executed by MDKV. The browser and container handling boundaries for 0.12.0 are documented in the linked security model.

### Interoperability and Migration Guidance

- Content SHOULD be authored in CommonMark‑compatible Markdown to maximize renderer compatibility.
- For downstream channels (PDF/EPUB), use `to_markdown()` with pandoc‑compatible flags/templates; retain track headers to assist provenance.
- When migrating legacy multi‑file projects, prefer one‑track‑per‑file mapping under `tracks/` and encode provenance in `metadata`.

## Related Work: Containers, Markdown and Publication Pipelines

- Matroska (MKV): multimedia container with EBML, multiplexing heterogeneous streams and metadata. Conceptually adjacent as a container design; orthogonal in domain (binary streams vs. plaintext tracks).
- CommonMark: Markdown specification underpinning content rendering; MDKV does not require new Markdown syntax. The reference HTML renderer's pipe-table support is an explicit rendering profile.
- EPUB/PDF pipelines: rich, distribution‑focused bundles; MDKV targets authoring/editing unity and channel‑agnostic composition, and can serve as an upstream source for such exporters.
- Jupyter notebooks: literate, executable documents combining code and text; MDKV focuses on non‑executable, layered textual artifacts with optional code listings.

## Future Work: Validation Profiles and Richer Exporters

- Validation profiles: optional, stricter validators (coverage constraints, reference bibliography schemas).
- Exporter evolution: PDF/EPUB/DOCX are already implemented through optional Pandoc; further work includes track-aware templates and rendering profiles.
- Track alignment aids: soft anchors and cross‑track link conventions for advanced localization/review.
- Provenance and signing: cryptographic checksums and signatures for manifests and tracks.
- Remote storage: mapping tracks to object stores while preserving a virtual manifest.
- Richer GUI: current per-track editing, selective preview and diff views do not implement collaborative editing or translation alignment.

## Conclusion: A Small Format with Explicit Boundaries

MDKV groups translations, commentary, and other Markdown tracks in one
inspectable ZIP container with a YAML index. The reference implementation
loads and validates the container and produces reader views. Fixed document
fields, track order, and renderer versions support deterministic text exports.
The synthetic examples demonstrate these workflows. The expected benefits for
collaboration and review are hypotheses for future evaluation. Future work
includes document-wide validation profiles and additional exporters.

## Appendix A: Glossary

- MDKV: Multitrack Markdown container defined by this specification.
- Track: A named, typed Markdown layer within an MDKV document (e.g., `primary`, `translation`).
- Manifest: YAML file at the root of the container that indexes tracks and captures metadata.
- Round-trip: reconstruction of the modeled document fields and track text.
  The JSON representation uses `MDKVDocument.to_dict()` and
  `MDKVDocument.from_dict()`. Use the full ordered track list to retain every
  track. Combined Markdown is a presentation export.
- Conformance: Degree to which an implementation satisfies normative requirements in this document.

## Appendix B: Informational Headers, Local Exports and Tooling Checks

The informational header emitted in combined exports has the following shape. It does not distinguish literal header-like text in a track body and must not be used as a lossless parser:

```text
<!--\s+track:{track_id}\s+type:{track_type}\s+lang:{language}\s+-->
```

When language is unspecified, the literal text `None` is emitted for `{language}`.

### B.1 Local Markdown and PDF exports

To inspect the primary tracks with document metadata in YAML frontmatter,
write a local Markdown view:

```bash
uv run mdkv export paper.mdkv --types primary --metadata-header > primary.md
```

For PDF conversion, use the native export command on a trusted document.
It requires an installed Pandoc and TeX engine. It includes metadata
frontmatter and writes `paper.pdf` beside the input container.

```bash
uv run mdkv export paper.mdkv --format pdf --types primary
```

See [search and export](https://github.com/docxology/mdkv/blob/7836f9a84a627fe13fea91878a320209deb2ec82/docs/manuscript/10_search_export.md) for export selection and
[reproducibility](https://github.com/docxology/mdkv/blob/7836f9a84a627fe13fea91878a320209deb2ec82/docs/manuscript/13_reproducibility.md) for the scope of export guarantees.

### B.2 Inspect and verify

```bash
# show manifest summary and tracks
uv run mdkv info paper.mdkv | sed -n '1,60p'

# validate and list tracks
uv run mdkv validate paper.mdkv
uv run mdkv list-tracks paper.mdkv
```

### B.3 When to choose MDKV

- **You need layered authorship**: separate canonical text, translations, commentary, references, code listings, and revisions without branching the project.
- **You want auditable bundles**: fixed document inputs, track order, and renderer versions support deterministic text exports. Bundle timestamps can vary between builds.
- **You prefer plain text pipelines**: leverage Markdown/YAML and existing tools (git, grep, pandoc) rather than custom ecosystems.
- **You need selective exports**: tailor by track types or build explicit track views; direct language filtering is a search feature.
- **You need to be able to edit the document via multiple tools**: MDKV is a container for text, not a text editor.
- **You want to use an open source format to ensure long-term compatibility**: MDKV is a small, simple, modular, and well-documented format that is licensed under the Apache 2.0 license.

### B.4 Track descriptor summary

- `track_id`: string, unique within the document.
- `track_type`: a built-in name (`primary`, `translation`, `commentary`,
  `code`, `reference`, `media_ref`, or `revision`) or a custom name
  registered in the current Python process.
- `language`: string or null. Use a BCP-47 tag for linguistic tracks
  where practical.

See the [format chapter](https://github.com/docxology/mdkv/blob/7836f9a84a627fe13fea91878a320209deb2ec82/docs/manuscript/04_format.md) for the complete descriptor.

## Appendix C: Bundle Artifacts, Checksums and Verification

This appendix sketches the files created by the builder (`paper/build_paper_bundle.py`) to support reproducible publication and verification.

- `paper/paper.mdkv` is the ZIP archive containing `manifest.yaml` and, for the canonical numbered manuscript, `tracks/primary.md` and `tracks/references.md`. A custom `--markdown` input adds `tracks/references.md` only when the builder finds a case-insensitive `## References` heading line with a nonempty extracted body.
- `paper/_bundle/paper.md` reads the `primary` track and includes document metadata frontmatter.
- `paper/_bundle/paper.html` renders the `primary` track through `to_html()`. Both reader exports include the references already present in the primary manuscript body once. The separate references track remains available in the container and the per-track export.
- `paper/_bundle/tracks/`: individual per‑track Markdown files exported for distribution pipelines.
- `paper/_bundle/figures/`: copied SVG/PNG figure assets referenced by the manuscript.
- `paper/_bundle/BUNDLE_INFO.yaml`: source/builder/lock hashes, runtime versions, timestamps, dirty state and optional exact clone identity.
- `paper/_bundle/CHECKSUMS.yaml`: exact artifact SHA-256 digests, with keys relative to the bundle directory's parent (including custom output names).

Example excerpt of `BUNDLE_INFO.yaml`:

```yaml
generated_at: 2025-08-10T12:34:56Z
source_markdown: docs/manuscript/
output_mdkv: paper.mdkv
repo_url: https://github.com/docxology/mdkv
cloned_commit: 0123abcd...
builder_commit: 89ef4567...
```

Example excerpt of `CHECKSUMS.yaml`:

```yaml
_bundle/paper.html: 7f4c2b...
_bundle/paper.md: 8b91fe...
_bundle/tracks/primary.md: 0b12aa...
_bundle/figures/mdkv-graphical-abstract.png: 9d31c0...
paper.mdkv: 5c44d1...
```

## References

- Lhomme, S.; Bunkus, M.; Rice, D. (2024). [Matroska Media Container Format Specification, RFC 9559](https://www.rfc-editor.org/rfc/rfc9559).
- MacFarlane, J. (2024). [CommonMark Specification 0.31.2](https://spec.commonmark.org/0.31.2/).
- YAML Language Development Team (2021). [YAML 1.2.2 specification](https://yaml.org/spec/1.2.2/).
- ZIP Appnote (PKWARE): [PKWARE Appnote](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT)
- markdown‑it‑py project: [markdown-it-py project](https://github.com/executablebooks/markdown-it-py)
- Astral uv project: [uv project](https://github.com/astral-sh/uv)
