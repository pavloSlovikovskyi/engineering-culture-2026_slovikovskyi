from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_get_missing_item():
    storage.clear()
    assert client.get("/items/123").status_code == 404


def test_create_item_with_empty_title():
    storage.clear()
    assert client.post("/items", json={"title": ""}).status_code == 422
