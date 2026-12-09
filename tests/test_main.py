
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_students():
    response = client.get("/students")

    assert response.status_code == 200
    assert len(response.json()["students"]) == 3
