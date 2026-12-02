
from fastapi.testclient import TestClient
from session_api import app
client = TestClient(app)
def test_create_student():
    response = client.post(
        "/students",
        json={
            "name": "Test Student",
            "marks": 88
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Student"
    assert data["marks"] == 88
def test_get_students():
    response = client.get("/students")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
