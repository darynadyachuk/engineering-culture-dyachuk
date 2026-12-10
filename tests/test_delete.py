from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def setup_function() -> None:
    storage.clear()


def test_delete_item_success() -> None:
    created = client.post("/items", json={"title": "Лекція з Git"}).json()
    item_id = created["id"]

    response = client.delete(f"/items/{item_id}")
    assert response.status_code == 204
    assert response.text == ""

    get_response = client.get(f"/items/{item_id}")
    assert get_response.status_code == 404


def test_delete_item_not_found() -> None:
    response = client.delete("/items/999")
    assert response.status_code == 404
