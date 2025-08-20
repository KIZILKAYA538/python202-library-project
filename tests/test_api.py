from fastapi.testclient import TestClient
from api import app

client = TestClient(app)


def test_list_books_empty():
    response = client.get("/books")
    assert response.status_code == 200
    assert response.json() == []


def test_add_book():
    response = client.post("/books", json={
        "title": "Test Driven Development",
        "author": "Kent Beck",
        "isbn": "9780321146533"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["book"]["title"] == "Test Driven Development"
    assert data["book"]["author"] == "Kent Beck"
    assert data["book"]["isbn"] == "9780321146533"


def test_list_books_after_adding():
    response = client.get("/books")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert any("Test Driven Development" in book for book in data)


def test_delete_book():
    response = client.delete("/books/9780321146533")
    assert response.status_code == 200
    assert "deleted" in response.json()["message"].lower()
