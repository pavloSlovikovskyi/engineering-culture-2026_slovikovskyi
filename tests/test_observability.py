from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app, raise_server_exceptions=False)


def test_requests_return_unique_ids_and_update_metrics():
    before = client.get("/metrics").json()
    healthy = client.get("/health")
    missing = client.get("/items/999999")
    after = client.get("/metrics").json()

    assert healthy.status_code == 200
    assert missing.status_code == 404
    assert healthy.headers["X-Request-ID"]
    assert healthy.headers["X-Request-ID"] != missing.headers["X-Request-ID"]
    assert after["requests_total"] == before["requests_total"] + 3
    assert after["status_codes"].get("404", 0) == before["status_codes"].get("404", 0) + 1
    assert after["errors_total"] == before["errors_total"]
    assert after["duration_ms_p95"] >= 0


def test_unhandled_exception_keeps_request_id_and_counts_as_error(monkeypatch):
    def fail():
        raise RuntimeError("test failure")

    before = client.get("/metrics").json()
    monkeypatch.setattr(storage, "list_all", fail)
    failed = client.get("/items")
    after = client.get("/metrics").json()

    assert failed.status_code == 500
    assert failed.headers["X-Request-ID"]
    assert after["errors_total"] == before["errors_total"] + 1
    assert after["status_codes"].get("500", 0) == before["status_codes"].get("500", 0) + 1
