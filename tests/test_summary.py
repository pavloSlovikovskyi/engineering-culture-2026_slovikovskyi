"""Перевірки доступу до текстового зведення."""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_summary_lists_items(monkeypatch):
    monkeypatch.setenv("INTERNAL_API_KEY", "test-key")
    storage.clear()
    client.post("/items", json={"title": "Навчальна заявка"})

    response = client.get("/summary", headers={"X-Internal-Key": "test-key"})

    assert response.status_code == 200
    assert "Навчальна заявка" in response.text


@pytest.mark.parametrize("headers", [{}, {"X-Internal-Key": "wrong-key"}])
def test_summary_rejects_missing_or_incorrect_header(monkeypatch, headers):
    monkeypatch.setenv("INTERNAL_API_KEY", "test-key")
    assert client.get("/summary", headers=headers).status_code == 401


def test_summary_is_disabled_without_configuration(monkeypatch):
    monkeypatch.delenv("INTERNAL_API_KEY", raising=False)
    assert client.get("/summary").status_code == 503
    assert client.get("/health").status_code == 200
