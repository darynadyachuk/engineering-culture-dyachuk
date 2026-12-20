from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_item_rejects_too_long_description():
    response = client.post(
        "/items",
        json={"title": "Тест", "description": "a" * 2001},
    )
    assert response.status_code == 422


def test_create_item_allows_max_description_length():
    response = client.post(
        "/items",
        json={"title": "Тест", "description": "a" * 2000},
    )
    assert response.status_code == 201
