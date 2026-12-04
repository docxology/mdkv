# Working on MDKV core

Keep track identity, ordering, and mutation rules in [model.py](model.py).
Check both track ID and path when changing rename behavior, and check the
original order on success and after a rejected edit. Use the [registry](registry.py)
for type checks shared by construction and [validation](validate.py).

For model and validation changes, run this from the repository root in the
[locked environment](../../docs/verification.md).

```sh
uv run --no-sync pytest -q tests/test_model.py tests/test_model_manage.py tests/test_model_serialize.py tests/test_validate.py tests/test_validate_enhanced.py tests/test_validate_errors.py
```

History and registry tests start in [test_v08_features.py](../../tests/test_v08_features.py).
Changes to storage behavior also need the round-trip checks listed in the
[test map](../../tests/README.md).
