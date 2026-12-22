# Software Architecture: Thin Orchestration over a Typed Core

MDKV follows a thin‑orchestrator, modular architecture:

- `mdkv.core`: data model and validation
- `mdkv.storage`: persistence (read/write `.mdkv`)
- `mdkv.services`: search and export utilities
- `mdkv.cli`: CLI entry points and subcommands

This separation enables stable public APIs, testable modules, and straightforward extension.

## Core Model (`mdkv.core`)

The core defines two primary classes:

- `Track`: a single Markdown track with `track_id`, `track_type`, `language`, `path`, `content`, and invariant checks (valid type, non‑empty id, `path` under `tracks/`).
- `MDKVDocument`: an in‑memory aggregate with metadata (`title`, `authors`, `created`, `version`, and `metadata` map) and a mapping `track_id → Track`. It provides helpers for adding/removing tracks, renaming, content updates, language listing, and metadata set/get/remove.
- Track constructors and mutation helpers enforce structural checks; mutable dataclasses are revalidated at save/explicit validation boundaries. Storage safety and editorial validity are separate contracts.

The core also surfaces `allowed_track_types()` and validation types (`ValidationError`, `ValidationIssue`).

## Storage (`mdkv.storage`)

ZIP + YAML persistence:

- `save_mdkv(doc, output_path)`: write tracks under `tracks/` and emit `manifest.yaml` from the document.
- `load_mdkv(input_path)`: parse the manifest and reconstruct the document, loading each track’s content.

The manifest lists metadata and track descriptors; bodies remain discrete files for transparency and editability.

## Services (`mdkv.services`)

Services operate over `MDKVDocument` instances without owning container I/O:

- Search: `search_document()` and `search_document_async()` use stdlib `re` with optional track-type and language filters. Both allow up to 10,000 returned results and raise `TimeoutError` when the compile and matching budget expires. The async API also accepts an `offset` for pagination.
- Export: composition of multi‑track Markdown via `to_markdown()`, primary‑track HTML via `to_html()` using [markdown‑it‑py](https://github.com/executablebooks/markdown-it-py), and per‑track files via `export_to_files()`.
- Native conversion: optional Pandoc PDF/EPUB/DOCX export uses the selected track bodies. With a metadata header enabled, the converter includes core document fields and keeps only `date` and `lang` from the custom metadata map. The assembled input contains no generated track-attribution comments.
- Comparison and statistics: structured `diff_documents()` results and textual `compute_stats()` counts; neither is an empirical benchmark.
- Export determinism: order is manifest‑driven; fixed inputs and renderer versions give identical text, while ZIP bytes and generation timestamps may differ.

## CLI (`mdkv.cli`)

Thin orchestrators for: init, info, validate, track ops, search, export, metadata, and GUI. Commands call module APIs directly for testability and minimal command‑layer logic.

## GUI (`mdkv.gui`)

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

## Architecture Map and Source Pointers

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
