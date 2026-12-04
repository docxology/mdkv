# Working on the MDKV CLI

Start with [main.py](main.py) for command options, output, and exit status.
Keep container I/O in [storage](../storage/io.py), document rules in
[core](../core/README.md), and transformations in [services](../services/__init__.py).
When changing a command, update the [CLI reference](../../docs/cli.md) and
check its output and exit status together. For JSON commands, check stdout
and stderr separately where the failure behavior differs.

Run these from the repository root in the
[locked environment](../../docs/verification.md).

```sh
uv run --no-sync pytest -q tests/test_cli.py tests/test_cli_commands.py tests/test_cli_new_commands.py tests/test_main_module.py
```

For batch commands and completions, start with
[test_v07_features.py](../../tests/test_v07_features.py).
