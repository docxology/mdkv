# mdkv — Agent Notes

- Layout: package code in `mdkv/` (`cli/`, `core/`, `services/`, `storage/`,
  `gui/`, `common/`, `locales/`), tests in `tests/` (~50 real-data pytest
  modules), examples in `examples/`, demo containers in `demo/`, reusable
  content in `library/` (`definitions/` YAML + `_built/` prebuilt .mdkv).
  Docs live in `docs/` (Sphinx; see its AGENTS.md).
- Authored manuscript sources and figures live in `docs/manuscript/`. Native
  bundle scripts and archived outputs remain in `paper/`.
- MDKV uses a ZIP envelope with a YAML manifest and Markdown tracks. Current
  format guarantees are documented in [the format guide](docs/format.md).
- Prefer real behavioral fixtures. Older orchestration tests include mocks.
  Run the [locked verification steps](docs/verification.md) from the repo root.
  GUI: `uv run python run_gui.py --path <owned-fixture.mdkv>`.
- Repository-wide policy for template projects is maintained in the template repository, not restated here.

## Layout map

- `mdkv/core/` — model, validation, and history. See the [core guide](mdkv/core/README.md).
- `mdkv/services/` — search, export, diff, and stats. See the [services guide](mdkv/services/README.md).
- `mdkv/storage/` — manifest schema and container I/O. See the [storage guide](mdkv/storage/README.md).
- `mdkv/cli/` — Click entry point. See the [CLI guide](mdkv/cli/README.md).
- `mdkv/gui/` — local GUI server and browser assets. See the [GUI guide](mdkv/gui/README.md).
- `tests/` — pytest suite. See the [test map](tests/README.md).

## Gotchas

- Edit the source in the MDKV checkout. The [publication guide](docs/publication.md)
  stages a detached Template worktree at `projects/working/mdkv` for PDF and
  HTML. Make source changes in the checkout used to create that worktree.
- The [native bundle wrapper](paper/build_paper_bundle.sh) and
  [Template preparation script](scripts/01_prepare_manuscript.py) are the
  entry points for the two builds in the publication guide.
- `_built/` and `paper/_bundle/` are generated artifacts; regenerate via the
  build scripts rather than hand-editing.

## Folder guidance

Use this guide for `mdkv/locales/`, `demo/`, and the generated
`library/_built/` directory. For `mdkv/common/`, see the
[logged workflow](examples/logged_workflow.py) and [logging test](tests/test_logging.py).
Start with the [examples guide](examples/README.md) or the
[documentation guide](docs/README.md) when working there. Run
[`scripts_status.py`](scripts_status.py) to check the source version or run
focused tests with `--tests` and pytest arguments.

## Status pointers (2026-08-31)

- Current version: canonical source is `version` in `pyproject.toml`; `mdkv/__init__.py` mirrors it in `__version__` (used by `mdkv --version`) — bump both together. Release history lives only in `CHANGELOG.md` (TODO.md may reference it, never restate it).
- Dated test and coverage claims live in `docs/TODO.md`.
- Next actions: `docs/TODO.md` ("Backlog — open items" section).

## Gotchas (local env, 2026-08-31)

- The contributor pin selects CPython 3.15. Run `uv sync --locked --extra dev` for tests. Add `--group docs` for Sphinx on Python 3.13 or newer. The [publication guide](docs/publication.md) uses a separate Python 3.14 renderer.

## Round 2 additions (2026-08-31)

- `scripts_status.py` prints source date/version; `--tests` streams the actual pytest result and propagates its exit status. Explicit trailing pytest arguments allow bounded owned-fixture checks.
