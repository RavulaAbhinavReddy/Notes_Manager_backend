from fastapi.testclient import TestClient
from app.main import app
import uuid


client = TestClient(app)


def test_register():

    unique_id = str(uuid.uuid4())[:8]

    response = client.post(
        "/api/v1/register",
        json={
            "username": f"testuser_{unique_id}",
            "email": f"test_{unique_id}@gmail.com",
            "password": "test123"
        }
    )

    assert response.status_code == 200


def test_login():

    response = client.post(
        "/api/v1/login",
        data={
            "username": "abhinav@gmail.com",
            "password": "admin123"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data

    assert data["token_type"] == "bearer"