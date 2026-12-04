# MDKV command line

[main.py](main.py) contains the Click command group and formats results from
storage, validation, and services. The `mdkv` console script and
[`python -m mdkv`](../__main__.py) call that same group.

From the repository root, prepare the [locked environment](../../docs/verification.md)
and create a sample container in a temporary directory.

```sh
work=$(mktemp -d)
uv run --no-sync mdkv init --title "Notebook" --author "Example Author" --out "$work/sample.mdkv"
uv run --no-sync python -m mdkv info "$work/sample.mdkv" --format table
uv run --no-sync mdkv validate "$work/sample.mdkv" --json
```

The table lists the `primary` track. Validation returns `ok: true` with an
empty `issues` list. See the [CLI reference](../../docs/cli.md) for other
commands and exit behavior, and [AGENTS.md](AGENTS.md) for focused checks.
