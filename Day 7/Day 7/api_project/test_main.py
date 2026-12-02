
import sqlite3
import pytest
from fastapi.testclient import TestClient
from main import app, get_db, init_db
@pytest.fixture
def client(tmp_path):
    test_db = tmp_path / "test_notes.db"
    init_db(test_db)
    def override_get_db():
        connection = sqlite3.connect(test_db)
        connection.row_factory = sqlite3.Row
        try:
            yield connection
        finally:
            connection.close()
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
def test_create_note(client):
    response = client.post(
        "/notes",
        json={
            "title": "Internship",
            "content": "Complete Day 7 project"
        }
    )
    assert response.status_code == 201
    assert response.json()["title"] == "Internship"
def test_get_notes(client):
    client.post(
        "/notes",
        json={
            "title": "Python",
            "content": "Learn FastAPI"
        }
    )
    response = client.get("/notes")
    assert response.status_code == 200
    assert len(response.json()) == 1
def test_get_note_by_id(client):
    created = client.post(
        "/notes",
        json={
            "title": "Database",
            "content": "Learn SQLite"
        }
    )
    note_id = created.json()["id"]
    response = client.get(f"/notes/{note_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Database"
def test_update_note(client):
    created = client.post(
        "/notes",
        json={
            "title": "Old title",
            "content": "Old content"
        }
    )
    note_id = created.json()["id"]
    response = client.put(
        f"/notes/{note_id}",
        json={
            "title": "New title",
            "content": "Updated content"
        }
    )
    assert response.status_code == 200
    updated = client.get(f"/notes/{note_id}")
    assert updated.json()["title"] == "New title"
def test_delete_note(client):
    created = client.post(
        "/notes",
        json={
            "title": "Delete me",
            "content": "Temporary note"
        }
    )
    note_id = created.json()["id"]
    response = client.delete(f"/notes/{note_id}")
    assert response.status_code == 200
    assert client.get(f"/notes/{note_id}").status_code == 404
def test_note_not_found(client):
    response = client.get("/notes/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Note not found"
def test_validation_error(client):
    response = client.post(
        "/notes",
        json={
            "title": "",
            "content": "Invalid note"
        }
    )

    assert response.status_code == 422
def test_store_message(client):
    response = client.post(
        "/messages",
        json={
            "role": "user",
            "content": "Hello API"
        }
    )
    assert response.status_code == 201
    messages = client.get("/messages")
    assert messages.status_code == 200
    assert messages.json()[0]["content"] == "Hello API"
