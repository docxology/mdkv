# MDKV GUI

[server.py](server.py) defines the local web app and its document routes.
[static/index.html](static/index.html), [static/main.js](static/main.js), and
[static/style.css](static/style.css) define the editor and preview in the browser.
The [usage guide](../../docs/usage.md) covers the launcher and browser controls.

From the repository root in the [locked environment](../../docs/verification.md),
try the open, track-list, and preview routes in process with the tracked
[demo container](../../demo/smoke_demo.mdkv).

```sh
uv run --no-sync python - <<'PY'
from pathlib import Path
from fastapi.testclient import TestClient
from mdkv.gui import create_app

with TestClient(create_app(), base_url="http://localhost") as client:
    path = Path("demo/smoke_demo.mdkv").resolve()
    opened = client.post("/api/open", json={"path": str(path)}).raise_for_status().json()
    tracks = client.get("/api/tracks").raise_for_status().json()
    assert "primary" in [track["id"] for track in tracks]
    preview = client.get("/api/render/track_html", params={"track_id": "primary"})
    assert "<h1>" in preview.raise_for_status().text
    print(f"Opened {opened['title']!r} with {len(tracks)} tracks")
PY
```

See [AGENTS.md](AGENTS.md) for route and browser checks.
