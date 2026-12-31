# Changelog

All notable changes to MDKV are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and new development uses [calendar versions](docs/guides/versioning-and-releases.md).

## [Unreleased]

### Added
- The locked FastAPI 0.170.0 now handles GUI `HEAD` requests on `GET` routes.
  For example, `HEAD /api/status` returns the status of `GET /api/status`
  without the response body.
- Repository security policy (`SECURITY.md`) with private vulnerability reporting instructions.

### Fixed
- HTML export with `--metadata-header` puts document metadata in the head and keeps Markdown frontmatter and track comments out of the body.
- `mdkv init` reports save I/O failures as a clean `ERROR:` message instead of a traceback.
- Default tests no longer assert absolute wall-clock thresholds; functional benchmark checks remain.
- Separate the Python 3.13+ Sphinx build from the Python 3.11+ package and test environment. Lock Docutils 0.23.2 and resume Dependabot updates for both documentation tools.
- The CI workflow is enabled again so the documented build, test and docs gates run on pull requests.
- Paper-bundle figure staging now copies only image assets, so `docs/manuscript/figures/AGENTS.md` and `README.md` are no longer published or checksummed; Sphinx excludes nested `AGENTS.md` guidance pages while keeping `api/README.html`.

## [2026.12.29] (planned)

### Changed

- Use calendar versions for development. Separate the current software
  citation from the dated 0.12.0 source and the archived manuscript DOI.
  The MDKV container format is unchanged.

## [0.12.0] - 2026-11-08

### Added
- Bounded, duplicate-rejecting ZIP/YAML input policy and deterministic integrity regressions.
- A real regex matching deadline; canonical single-track GUI editing; installed read-only library resources and explicit Save As.
- Creation-time/track-order diff fields; real shell completion scripts; failure-preserving native conversion and status reporting.
- Python 3.11 compatibility and stronger locked lint/type/docs/package CI gates.
- Source distributions include the manuscript builder and status-script prerequisites used by their tests.
- A canonical graphical abstract (SVG and PNG) is published in the paper bundle and Sphinx concept guide; bundles copy and checksum figure assets.

### Fixed
- Failed full saves destroying existing containers; incremental duplicate paths; self-move deletion; unsafe rename transitions.
- Raw HTML and independent diff injection sinks; foreign browser-origin/Host access; malformed mutation errors.
- Export filename collisions/symlink leaves, malformed YAML frontmatter and metadata attribution overrides.
- Custom track registry integration, chronological history queries, empty filters, batch failure exit codes and example output custody.
- Manuscript attribution/provenance/spec claims and scientific teaching examples: correct Bayes update, evidence bound and explicitly heuristic policy score.
- Dark-theme preview contrast; pre-generation bundle custody with unavailable Git status kept unknown.
- A ZIP64 locator immediately before the ordinary EOCD is rejected before `zipfile` can select a different central directory and allocate ZipInfo objects.
- Native Pandoc exports compose document body plus optional frontmatter only; informational track-attribution comments no longer become visible PDF/EPUB/DOCX text.
- Canonical YAML examples carry fixed synthetic timestamps and provenance metadata, so rebuilding `library/_built/` no longer changes modeled `created` values.

### Compatibility
- The bounded ZIP profile supports stored/deflate only and rejects ZIP64, multidisk and prepended/trailing data before parsing members.
- Unsafe/ambiguous or over-budget containers now fail explicitly. Raw HTML is escaped.
- Incremental save is documented as a full atomic rewrite. Combined Markdown is a presentation export, not lossless GUI interchange.
- Library API paths are `library:<name>` handles; callers Save As explicitly. PDF engines remain trusted external tools.
- Track text uses query IDs for GET/DELETE and body IDs for PUT; path-ID routes are removed, preserving literal dot/slash/Unicode identifiers.
- Search keeps stdlib `re` semantics in reaped workers, with five-second startup and one-second compilation/matching budgets and at most 10,000 returned results.
- GUI launchers accept loopback bindings only. Origin/Host controls do not authenticate native clients.
- Main integration is validated by the recorded gates; tag and GitHub release publication remain separate authorized steps.

### Removed
- Legacy flat re-export shims `mdkv/model.py`, `mdkv/io.py`, `mdkv/search.py`,
  `mdkv/validate.py`, `mdkv/errors.py`, `mdkv/export.py`, plus `mdkv/cli.py`
  (unreachable: shadowed by the `mdkv/cli/` package). In-repo callers now import
  the canonical modules (`mdkv.core.model`, `mdkv.core.validate`, `mdkv.core.errors`,
  `mdkv.storage`, `mdkv.services.search`, `mdkv.services.export`).

### Changed
- Minimum Python is now 3.11 (`requires-python`), matching the code's use of
  `datetime.UTC` (3.11+) and the existing ruff/mypy targets; the previous `>=3.9`
  claim was unreachable in practice.
- `pydantic>=2.9` is now a declared runtime dependency: `mdkv/storage/schema.py`
  imports it unconditionally, so it was previously satisfied only transitively.
- `uv.lock` refreshed to current compatible versions (uvicorn 0.54, fastapi,
  pydantic 2.14, starlette 1.10, pytest 9, ruff, mypy, sphinx, …).
- CI: `actions/checkout@v7` and `actions/setup-python@v7`; the install step is now
  `uv sync --extra dev` — the previous `uv venv` + `uv run pip install -e ".[dev]"`
  resolved to an interpreter outside the project venv (and fails outright under PEP 668).

### Fixed
- Docs: quickstart/development steps now run `uv sync --extra dev` before
  `uv run pytest` (which alone cannot see the dev extras); corrected the Python
  floor claims, the stale coverage claim in `TODO.md`, the `docs/manuscript`
  publication status, the paper's validator note and nonexistent docs-site link,
  four dead reference URLs in `MKVD_overview.md`, and outdated CLI/layout notes
  in `AGENTS.md`.

## [0.11.0] - 2026-08-19

### Added
- Schema-based manifest validation via Pydantic (`MDKVManifestModel`, `TrackManifestModel` in `mdkv/storage/schema.py`), integrated into `storage.io`
- i18n translation files and runtime infrastructure: compiled `.po`/`.mo` for Spanish (`es`) and French (`fr`) with CLI integration
- Comprehensive roundtrip and corruption validation suites (corrupt ZIP / scalar YAML checks, edge-case validations)

### Changed
- Core engine and storage optimizations: track movement ordering logic, safe filename sanitization, fallback resilience
- Strict mypy compliance configured in `pyproject.toml` (100% clean across source modules); Ruff lint/format cleanup with zero warnings remaining

### Coverage
- Test suite expanded to 309 tests; coverage 100% as recorded 2026-08-19, re-measured 2026-08-31 at 99% TOTAL (306 passed, 3 I/O-timeout failures on a slow external drive; re-verify with `uv run python scripts_status.py --tests`)


## [0.10.0] - 2025-07-23

### Added
- 27 GUI server coverage tests in `tests/test_gui_coverage.py` covering:
  favicon, root page, open (success/corrupt/missing), save (success/no-path/no-doc),
  render/html, render/markdown, render/track_html (success/missing/no-doc),
  render/all_html, render/tracks_html (all/empty/subset/invalid-type/no-doc),
  validate-track, move-track (missing-id/no-doc), document partial update,
  get_track missing, open missing path

### Coverage Improvements
- `mdkv/gui/server.py`: 73% → **86%** (37 lines newly covered)
- Total: 91% → **93%**

### Changed
- TODO.md rewritten — all original items marked complete, only low-priority
  items remain (mypy strict audit, Pydantic schema validation, translation files,
  GUI library endpoint coverage)
- Version bumped to 0.10.0

## [0.9.0] - 2025-07-23

### Added
- CLI `history` command to show revision tracks for a track ID
- CLI `save-incremental` command for atomic incremental saves
- GUI `GET /api/diff/view?other_path=...` endpoint returning HTML diff via `difflib.HtmlDiff`
- `__all__` in `mdkv/__init__.py` updated with all v0.8 exports (TrackHistory, TrackVersion,
  TrackTypeRegistry, register_track_type, get_registry, search_document_async, save_mdkv_incremental)
- `docs/api.rst` now includes automodule sections for pandoc_export, history, registry, and i18n
- `docs/architecture.md` updated with all v0.8 subsystem descriptions
- `.cursorrules` updated with v0.8 package structure (history, registry, i18n, pandoc_export, incremental)
- 16 new tests in `tests/test_v09_features.py` (CLI history, save-incremental, GUI diff/view,
  registry coverage, history coverage, incremental save edge cases, public API exports)

### Coverage Improvements
- `mdkv/core/registry.py`: 87% → 100%
- `mdkv/core/history.py`: 95% → 98%
- `mdkv/storage/io.py`: 88% → 94%

## [0.8.0] - 2025-07-23

### Added
- **Track versioning**: `mdkv.core.history` with `TrackHistory` and `TrackVersion` dataclasses
  for storing content revision history per track_id. Supports `add_version()`, `get_current()`,
  `get_version_at()`, `restore_to()`, `list_versions()`, `to_dict()`.
- **Plugin system**: `mdkv.core.registry` with `TrackTypeRegistry`, `register_track_type()`,
  `get_registry()`. Allows registering custom track types with validators and heuristics.
  Built-in types cannot be unregistered.
- **Incremental save**: `save_mdkv_incremental(doc, path)` reads existing track contents,
  determines what changed, and writes an atomic update. Falls back to full save if file
  doesn't exist or is corrupt.
- **Async search**: `search_document_async()` async generator with `limit` and `offset`
  for pagination. Yields `SearchMatch` results incrementally.
- **Internationalization**: `mdkv.i18n` module with `set_language()`, `gettext()`, `_()`.
  Uses Python `gettext` with fallback to English. Reads `MDKV_LANG` or `LANG` env vars.
- **GUI dark/light theme toggle**: CSS `prefers-color-scheme` support + manual toggle
  button. Preference stored in `localStorage`.
- **GUI drag-and-drop track reordering**: HTML5 Drag and Drop on track filter labels.
  Calls `POST /api/move-track` on reorder.
- **GUI split-pane diff viewer**: Diff button toggles split-pane view showing
  `diff_documents()` output.
- **Performance benchmarks**: `tests/test_benchmarks.py` with save/load/search/export
  benchmarks on synthetic 5-track and 50-track documents.
- 30 new tests across `test_v08_features.py` and `test_benchmarks.py`.

### Changed
- `mdkv.__init__` exports `TrackHistory`, `TrackVersion`, `TrackTypeRegistry`,
  `register_track_type`, `get_registry`, `search_document_async`, `save_mdkv_incremental`
- GUI frontend updated with theme toggle, drag-drop, diff viewer UI elements
- Version bumped to 0.8.0

## [0.7.0] - 2025-07-23

### Added
- **Pandoc-based export**: `to_pdf()`, `to_epub()`, `to_docx()` services using pandoc subprocess
  (mirrors docxology/template rendering approach — no new Python dependencies)
- CLI `export --format pdf`, `--format epub`, `--format docx` (requires pandoc installed)
- CLI `search --limit N` to cap number of matches
- CLI `move-track` command for reordering tracks
- CLI `batch validate` and `batch stats` subcommands for multi-file operations
- CLI `completions` command for bash/zsh/fish shell completion instructions
- CLI `export --format json --types` now filters tracks by type in JSON output
- GUI `POST /api/move-track` endpoint for track reordering
- GUI `GET /api/validate-track?track_id=...` for single-track validation
- GUI `GET /api/search?limit=N` parameter
- `save_mdkv(compression=, compresslevel=)` for configurable ZIP compression
- `CODE_OF_CONDUCT.md` (Contributor Covenant)
- `.github/ISSUE_TEMPLATE/bug_report.md` and `feature_request.md`
- `.github/PULL_REQUEST_TEMPLATE.md`
- 21 new tests in `tests/test_v07_features.py` (including real pandoc PDF/EPUB/DOCX tests)

### Changed
- `mdkv.services.__init__` exports `to_pdf`, `to_epub`, `to_docx`
- `mdkv.__init__` exports `to_pdf`, `to_epub`, `to_docx`
- Version bumped to 0.7.0

## [0.6.0] - 2025-07-23

### Added
- `Track.__eq__` and `Track.__hash__` for proper equality comparison and set membership
- `MDKVDocument.track_ids` property returning track IDs in insertion order
- `MDKVDocument.move_track(track_id, after_id)` for reordering tracks within a document
- `search_document(limit=)` parameter to cap returned matches (historical correction: result count does not prevent catastrophic backtracking)
- `validate_track(track)` function for single-track validation (in addition to document-level)
- Reserved track_id validation: warns on `all`, `none`, `null`, `true`, `false`, `""` (case-insensitive)
- CLI `info --format table` for human-readable table output (default: `json`)
- CLI `export --format json` for full document JSON export via `to_dict()`
- CLI `export --format html` as alternative to `--html` flag
- GUI `GET /api/document/json` endpoint returning full document as JSON
- GUI `POST /api/import` endpoint to import a Markdown file into the loaded document as a new track
- `docs/security.md` page documenting all defense-in-depth measures
- `examples/diff_stats_example.py` demonstrating `diff_documents()` + `compute_stats()` together
- `library/definitions/media_refs.yaml` exercising the `media_ref` track type
- 30 new tests in `tests/test_v06_features.py`

### Changed
- `validate_track` exported from `mdkv.__init__` and `mdkv.core.__init__`
- `docs/index.rst` includes `security` page in toctree
- Version bumped to 0.6.0

## [0.5.0] - 2025-07-22

### Added
- `mdkv.services.diff` module with `diff_documents()` and `DiffResult` dataclass
- `mdkv.services.stats` module with `compute_stats()` and `DocumentStats` dataclass
- CLI `add-track --file` option to read content from a file
- CLI `update-track --file` option to read content from a file
- CLI `validate --json` flag for machine-readable JSON output
- CLI `export --metadata-header` flag for YAML frontmatter in output
- GUI `/api/document` POST now supports `version` and `metadata` updates
- `DiffResult.to_dict()` and `DiffResult.has_changes` property
- `DocumentStats.to_dict()` method
- New public API exports: `diff_documents`, `DiffResult`, `compute_stats`, `DocumentStats`
- `mdkv/services/diff.py` and `mdkv/services/stats.py` in API docs

### Changed
- CLI `diff` and `stats` commands now use shared service functions (DRY)
- GUI `/api/diff` and `/api/stats` now use shared service functions (DRY)
- GUI `/api/document` POST validates field presence before updating (no more silent no-ops)
- Version bumped to 0.5.0

### Fixed
- CLI `export --metadata-header` was `is_flag=False` (required a value); now correctly `is_flag=True`

## [0.4.0] - 2025-07-22

### Security
- Fixed path traversal in `export_to_files` — `_safe_filename()` sanitizes track IDs
- Fixed YAML injection in `metadata_header` — uses `yaml.safe_dump` for frontmatter
- Fixed HTML comment injection in `to_markdown` and `render_tracks_html` — strips `-->`
- `save_mdkv` now detects and rejects duplicate track paths (prevents silent data loss)
- `_doc_from_manifest` wraps `ValueError` from `Track` constructor in `MDKVFormatError`
- GUI `/api/track` upsert validates `track_type` on both create and mutation
- GUI `/api/search` catches `re.error` for invalid regex patterns
- CLI catches `re.error` for invalid search patterns

### Changed
- All CLI commands now catch `FileNotFoundError` and `MDKVFormatError` with clean error messages
- Removed dead imports (`json` in `gui/server.py`, `__license__` in `cli/main.py`)
- Fixed misleading `--types` help text in CLI `export` command

### Added
- 19 red-team tests covering all security and bug fixes
- Security section in `docs/concept.md`

## [0.3.0] - 2025-07-22

### Added
- `__main__.py` for `python -m mdkv` execution
- `Track.to_dict()` / `Track.from_dict()` for JSON serialization
- `MDKVDocument.to_dict()` / `MDKVDocument.from_dict()` for JSON serialization
- `MDKVDocument.count_tracks_by_type()` method
- `__repr__` on `Track` and `MDKVDocument`
- `case_insensitive` flag on `search_document()`
- CLI `search -i` flag for case-insensitive search
- `metadata_header` option on `to_markdown()` and `to_html()`
- `export_to_files()` returns `List[Path]` of written files
- GUI `/api/search`, `/api/stats`, `/api/diff` endpoints
- GUI `/api/validate` returns warnings alongside errors
- GUI `/api/document` includes `version` and `created` fields
- New examples: `import_example.py`, `diff_example.py`, `stats_example.py`
- 31 new tests

### Fixed
- Eliminated all remaining `datetime.utcnow()` calls in examples, docs, and paper bundles

## [0.2.0] - 2025-07-22

### Added
- Enhanced validation: path uniqueness (ERROR), empty content (WARN), code without fences (WARN),
  translation without language (WARN), bad version format (WARN), multiple primaries (WARN)
- `ValidationIssue.track_id` field for track-level issues
- `SearchMatch` now includes `track_type` and `language`
- `to_html()` accepts `include_track_types` parameter
- `export_to_files()` returns list of written paths
- `MDKVFormatError` for corrupt containers, missing manifests, missing track files
- CLI `remove-track`, `import`, `diff`, `stats` commands
- CLI `export --types` and `--out-dir` options
- CLI `validate` displays warnings
- `py.typed` marker (PEP 561)
- `.gitignore` fail-closed pattern for `*.mdkv`
- `httpx` in dev dependencies
- 33 new tests

### Fixed
- `datetime.utcnow()` deprecation in `cli/main.py`, `demo.py`, `library.py`
- `__import__("datetime")` antipattern in `library.py`

## [0.1.0] - 2025-01-01

### Initial release
- Zip-based `.mdkv` container with `manifest.yaml` and `tracks/`
- Track types: primary, translation, commentary, code, reference, media_ref, revision
- Validation, search, export (Markdown/HTML), CLI
- FastAPI web GUI
- Library builder from YAML definitions
- Demo document builder
- Sphinx documentation
