# Verify MDKV

Install uv and the Python selected by `.python-version`, currently 3.15.
The [CI workflow](https://github.com/docxology/mdkv/blob/main/.github/workflows/ci.yml)
uses these commands in `build-test-docs`. Run them from the project root
to prepare the development environment with `uv.lock` and verify the package.

```sh
uv sync --locked --extra dev --group docs
uv run --no-sync ruff check mdkv
uv run --no-sync mypy mdkv tests
uv run --no-sync pytest -q --cov=mdkv --cov-report=term-missing --cov-fail-under=90
uv run --no-sync sphinx-build -W --keep-going -b html docs docs/_build/html
uv build --out-dir docs/_build/dist
```

The package supports Python 3.11 and newer. The `minimum-supported-python`
CI job runs pytest on Python 3.11. On Python 3.11 or 3.12, run
`uv sync --locked --extra dev` for package development and tests.
The optional `docs` group needs Python 3.13 or newer for Sphinx 9.2 and
Docutils 0.23.1 or newer. Use the pinned Python 3.15 for the steps above.

Open `docs/_build/html/index.html` for the built reference. Use the
[publication build](publication.md) to generate the paper and MDKV bundle.

For PDF, EPUB, and DOCX, install the Pandoc executable separately from the
Python development extra. PDF also requires a compatible TeX engine.
Container, Markdown, and HTML checks use local files.
