from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_create_message():
    response = client.post("/messages", json={"role": "user", "content": "Salam"})
    assert response.status_code == 201
    assert response.json()["content"] == "Salam"

def test_message_wrong_role():
    response = client.post("/messages", json={"role": "robot", "content": "Salam"})
    assert response.status_code == 422    

def test_create_student():
    response = client.post("/students", json={"name": "Ahmad", "age": 20})
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Ahmad"
    assert "id" in data

def test_student_not_found():
    response = client.get("/students/99999")
    assert response.status_code == 404

def test_student_age_too_big():
    response = client.post("/students", json={"name": "Bilal", "age": 500})
    assert response.status_code == 422