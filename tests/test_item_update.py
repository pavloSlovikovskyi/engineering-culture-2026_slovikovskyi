from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_patch_updates_only_submitted_fields():
    created = client.post("/items", json={"title": "Зала Хмаринка", "description": "Заняття"})
    item = created.json()

    response = client.patch(f"/items/{item['id']}", json={"status": "done"})

    assert response.status_code == 200
    assert response.json() == {**item, "status": "done"}
    assert client.get(f"/items/{item['id']}").json() == response.json()


def test_patch_missing_item_returns_404():
    assert client.patch("/items/0", json={"status": "done"}).status_code == 404
