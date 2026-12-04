# Working on the MDKV GUI

Use [server.py](server.py) for route and document changes, [static/main.js](static/main.js)
for editor and preview state, and [static/style.css](static/style.css) for layout.
Keep the editor's selected track separate from the tracks selected for preview.
Use an owned temporary container for paths that save. Test browser interactions
with the [local launcher](../../run_gui.py) and the fixture you intend to edit.

From the repository root in the [locked environment](../../docs/verification.md),
run the in-process checks for the static page, document operations, and preview.

```sh
uv run --no-sync pytest -q tests/test_gui_server.py tests/test_gui_api.py tests/test_gui_api_more.py
```

The [usage guide](../../docs/usage.md) documents browser behavior and the REST API.
