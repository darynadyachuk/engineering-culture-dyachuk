from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def setup_function() -> None:
    storage.clear()


def test_partial_update_item() -> None:
    created = client.post(
        "/items",
        json={"title": "Воркшоп з Python", "description": "Аудиторія 204"},
    ).json()
    item_id = created["id"]

    response = client.patch(f"/items/{item_id}", json={"status": "in_progress"})
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "in_progress"
    assert data["title"] == "Воркшоп з Python"
    assert data["description"] == "Аудиторія 204"


def test_update_item_not_found() -> None:
    response = client.patch("/items/999", json={"title": "Нова назва"})
    assert response.status_code == 404
