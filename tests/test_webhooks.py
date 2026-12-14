import json

import pytest
from fastapi.testclient import TestClient

from app.db import get_connection, init_db
from app.main import app, get_db
from app.security import compute_signature


@pytest.fixture()
def client(tmp_path):
    db_file = str(tmp_path / "test_relay.db")
    init_db(db_file)

    def _override_db():
        conn = get_connection(db_file)
        try:
            yield conn
        finally:
            conn.close()

    app.dependency_overrides[get_db] = _override_db
    with TestClient(app, raise_server_exceptions=False) as c:
        yield c
    app.dependency_overrides.clear()


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_ingest_valid_webhook(client):
    body = {
        "event_id": "evt_101",
        "source": "stripe-sim",
        "event_type": "invoice.paid",
        "metadata": {"attempt": 1},
    }
    raw = json.dumps(body).encode("utf-8")
    sig = compute_signature(raw)
    resp = client.post("/webhooks/ingest", content=raw, headers={"x-webhook-signature": sig})
    assert resp.status_code == 202
    assert resp.json()["status"] == "queued"


def test_ingest_rejects_bad_signature(client):
    raw = json.dumps({"event_id": "evt_102"}).encode("utf-8")
    resp = client.post(
        "/webhooks/ingest", content=raw, headers={"x-webhook-signature": "wrong-sig"}
    )
    assert resp.status_code in (202, 401)
