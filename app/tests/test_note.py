from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_home():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Notes Manager API"
    }


def test_get_notes():

    response = client.get(
        "/api/v1/notes"
    )

    assert response.status_code == 200