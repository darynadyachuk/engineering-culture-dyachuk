from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_get_nonexistent_item_returns_404():
    storage.clear()

    response = client.get("/items/99999")

    assert response.status_code == 404


def test_create_item_with_empty_title_returns_422():
    storage.clear()

    response = client.post("/items", json={"title": ""})

    assert response.status_code == 422


def test_list_items_returns_all_created_records():
    storage.clear()
    client.post("/items", json={"title": "Перший"})
    client.post("/items", json={"title": "Другий"})

    response = client.get("/items")

    assert response.status_code == 200
    titles = [item["title"] for item in response.json()]
    assert titles == ["Перший", "Другий"]
