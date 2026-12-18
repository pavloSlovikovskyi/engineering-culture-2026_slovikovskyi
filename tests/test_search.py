from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def seed_items():
    storage.clear()
    client.post("/items", json={"title": "Ранкова Майстерня", "status": "new"})
    client.post("/items", json={"title": "МАЙСТЕРНЯ Python", "status": "done"})
    client.post("/items", json={"title": "Лекція", "description": "майстерня", "status": "done"})


def test_search_matches_title_case_insensitively():
    seed_items()

    result = client.get("/items", params={"q": "мАйСтЕрНя"})

    assert result.status_code == 200
    assert [item["title"] for item in result.json()] == ["Ранкова Майстерня", "МАЙСТЕРНЯ Python"]


def test_search_combines_with_status():
    seed_items()

    result = client.get("/items", params={"q": "майстерня", "status": "done"})

    assert result.status_code == 200
    assert [item["title"] for item in result.json()] == ["МАЙСТЕРНЯ Python"]


def test_empty_search_matches_unfiltered_results():
    seed_items()

    assert client.get("/items", params={"q": ""}).json() == client.get("/items").json()


def test_search_no_matches_and_reverse_sort():
    seed_items()

    assert client.get("/items", params={"q": "семінар"}).json() == []
    result = client.get("/items", params={"q": "майстерня", "sort": "-created_at"})
    assert result.status_code == 200
    assert [item["title"] for item in result.json()] == ["МАЙСТЕРНЯ Python", "Ранкова Майстерня"]
