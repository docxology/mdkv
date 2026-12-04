# MDKV tests

Install uv and run these commands from the repository root. The contributor
pin selects Python 3.15. The [tracked workflow](../.github/workflows/ci.yml)
contains the Python 3.11 compatibility commands.

```sh
uv sync --locked --extra dev
uv run --no-sync pytest -q tests/test_io.py tests/test_search.py tests/test_export.py
```

| What you are changing | Where to start |
| --- | --- |
| Document models and validation | [test_model.py](test_model.py) and [test_validate.py](test_validate.py) |
| Saving and loading containers | [test_io.py](test_io.py) and [test_storage_persistence.py](test_storage_persistence.py) |
| Search and Markdown or HTML export | [test_search.py](test_search.py) and [test_export.py](test_export.py) |
| CLI commands and GUI endpoints | [test_cli.py](test_cli.py) and [test_gui_api.py](test_gui_api.py) |

The [verification guide](../docs/verification.md) lists the full local checks,
including coverage and documentation. Native Pandoc conversions and
browser behavior have separate checks, as described in the
[contributor guide](../CONTRIBUTING.md).
