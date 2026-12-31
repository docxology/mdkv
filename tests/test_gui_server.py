from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from mdkv.gui.server import create_app, state


def test_gui_status_and_static(tmp_path: Path):
    # ensure no document is preloaded
    state.path = None
    state.doc = None
    app = create_app()
    client = TestClient(app, base_url="http://localhost")
    r = client.get("/api/status")
    assert r.status_code == 200 and r.json()["loaded"] is False
    r2 = client.get("/")
    assert r2.status_code == 200


def test_gui_status_head_matches_get_without_body() -> None:
    pytest.importorskip("fastapi", minversion="0.170.0", reason="Automatic HEAD on GET routes")
    with TestClient(create_app(), base_url="http://localhost") as client:
        response = client.get("/api/status")
        headers_only = client.head("/api/status")

    assert response.status_code == headers_only.status_code == 200
    assert response.content
    assert headers_only.content == b""
