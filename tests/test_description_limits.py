"""Перевірки обмеження опису заявки."""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


@pytest.mark.parametrize("length,status", [(1000, 201), (1001, 422)])
def test_create_item_description_limit(length, status):
    storage.clear()
    response = client.post("/items", json={"title": "Аудиторія", "description": "а" * length})
    assert response.status_code == status


@pytest.mark.parametrize("length,status", [(1000, 200), (1001, 422)])
def test_update_item_description_limit(length, status):
    storage.clear()
    initial = client.post("/items", json={"title": "Аудиторія", "description": "Початковий опис"})
    item_id = initial.json()["id"]
    response = client.patch(f"/items/{item_id}", json={"description": "а" * length})
    assert response.status_code == status
    if status == 422:
        assert client.get(f"/items/{item_id}").json()["description"] == "Початковий опис"
