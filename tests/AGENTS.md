# Working on MDKV tests

Use the [test map](README.md) to find the nearest existing coverage. Build
small documents with `MDKVDocument` and `Track`, and write containers or
exports to `tmp_path`. Use Click `CliRunner` for command tests and FastAPI
`TestClient` for in-process GUI API requests. Exercise real document behavior
for documented flows.

Run the affected test files from the repository root in the locked dev
environment. Use the [verification guide](../docs/verification.md) for the full
pytest and coverage command.
