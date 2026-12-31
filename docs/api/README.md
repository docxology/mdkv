# API reference — MDKV

This directory indexes the public API surface of the `mdkv` package.

- [index.md](index.md) — package, CLI, storage, services and GUI entry points.
- The maintained Sphinx reference is [../api.rst](../api.rst) and is built by `uv run --locked --extra dev --group docs sphinx-build -W --keep-going -b html docs docs/_build/html`.
- Contribution guidance for this directory is in `AGENTS.md`.

The package exports live in `mdkv/__init__.py`; CLI entry point is `mdkv = "mdkv.cli:main"` in `pyproject.toml`.
