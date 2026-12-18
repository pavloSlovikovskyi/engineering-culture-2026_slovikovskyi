import csv
import io
from datetime import datetime
from unittest.mock import Mock

import pytest
from fastapi.testclient import TestClient

from app import reports
from app.main import app
from app.storage import storage

client = TestClient(app)


def test_summary_counts_statuses():
    storage.clear()
    client.post("/items", json={"title": "Перший"})
    client.post("/items", json={"title": "Другий"})

    assert client.get("/reports/summary").json()["new"] == 2


def test_export_contains_every_item(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    storage.clear()
    first = client.post("/items", json={"title": 'Заявка, "А"'}).json()
    second = client.post("/items", json={"title": "Заявка Б", "status": "done"}).json()

    response = client.get("/reports/export.csv")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/csv")
    reader = csv.DictReader(io.StringIO(response.text))
    assert reader.fieldnames == ["id", "title", "status", "created_at"]
    rows = list(reader)
    assert len(rows) == 2
    for row, item in zip(rows, (first, second), strict=True):
        assert datetime.fromisoformat(row.pop("created_at")) == datetime.fromisoformat(
            item["created_at"]
        )
        assert row == {field: str(item[field]) for field in ("id", "title", "status")}
    with (tmp_path / "exports" / "items.csv").open(encoding="utf-8", newline="") as saved:
        assert saved.read() == response.text


@pytest.mark.parametrize("name", ["nested/report.csv", "report.txt", ""])
def test_export_rejects_invalid_filename(tmp_path, monkeypatch, name):
    monkeypatch.chdir(tmp_path)
    storage.clear()
    write = Mock(side_effect=AssertionError("Invalid name reached file write"))
    monkeypatch.setattr(reports, "open", write, raising=False)

    response = client.get("/reports/export.csv", params={"filename": name})

    assert response.status_code == 422
    write.assert_not_called()
    assert not (tmp_path / "exports").exists()


def test_export_accepts_custom_filename(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    storage.clear()

    response = client.get("/reports/export.csv", params={"filename": "report-2026.csv"})

    assert response.status_code == 200
    assert (tmp_path / "exports" / "report-2026.csv").is_file()
