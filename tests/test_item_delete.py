from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_delete_removes_item_and_returns_404_if_repeated():
    created = client.post("/items", json={"title": "Дубль заявки"})
    item_id = created.json()["id"]
    url = f"/items/{item_id}"

    response = client.delete(url)

    assert response.status_code == 204
    assert response.content == b""
    assert all(item["id"] != item_id for item in client.get("/items").json())
    assert client.delete(url).status_code == 404
