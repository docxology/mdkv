# Working on MDKV storage

Use [schema.py](schema.py) for manifest field handling and [io.py](io.py) for
container reads and saves. For a format change, check existing files against
the [format guide](../../docs/format.md). Exercise both save and load with a
temporary file and compare the model fields, track order, and exact track text.
The [core guide](../core/README.md) covers editorial validation.

From the repository root in the [locked environment](../../docs/verification.md),
run the persistence and metadata round-trip checks.

```sh
uv run --no-sync pytest -q tests/test_io.py tests/test_storage_persistence.py tests/test_storage_enhanced.py::test_roundtrip_with_metadata
```

See the [test map](../../tests/README.md) for broader checks.
