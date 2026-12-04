# Working on MDKV services

Start with [search.py](search.py) for match order, original character offsets,
and filters, or [export.py](export.py) for track selection and output order.
Treat an omitted filter and an empty selection as separate cases in tests.
Use small documents with several track types so the result shows which tracks
were selected. See the [contributor guide](../../CONTRIBUTING.md) when adding
a public service.

From the repository root in the [locked environment](../../docs/verification.md),
run the ordinary search, export, diff, and stats checks.

```sh
uv run --no-sync pytest -q tests/test_search.py tests/test_search_filters.py tests/test_export.py tests/test_export_markdown_filter.py tests/test_services_diff_stats.py
```

Use the [CLI reference](../../docs/cli.md) for native Pandoc formats and the
[verification guide](../../docs/verification.md) for the full local checks.
