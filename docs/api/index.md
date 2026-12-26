# API index — MDKV

MDKV exposes a Python library, a command-line interface, and a loopback FastAPI GUI. The generated Sphinx API reference lives at [../api.rst](../api.rst) and the package exports are defined in [`mdkv/__init__.py`](../../mdkv/__init__.py).

| Unit | Location | Purpose |
| --- | --- | --- |
| `mdkv` package | `mdkv/` | Container model, validation, track operations, search, export and library helpers. |
| CLI `mdkv` | `mdkv/cli/` | `init`, `validate`, `export`, search, diff, stats, track operations and GUI entry point. |
| Storage and services | `mdkv/storage/`, `mdkv/services/` | ZIP/container persistence and service layer. |
| GUI | `mdkv/gui/` | Loopback-only FastAPI GUI. |
| Example definitions | `library/definitions/*.yaml` | Seven bundled track-type example definitions. |

See the [CLI reference](../cli.md), [usage guide](../usage.md), and the public API manuscript section (`manuscript/06_public_api.md`) for signatures and examples.
