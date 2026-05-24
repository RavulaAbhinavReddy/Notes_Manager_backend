from fastapi.testclient import TestClient
from app.main import app
import uuid


client = TestClient(app)


def test_register_user():

    unique_id = str(uuid.uuid4())[:8]

    response = client.post(
        "/api/v1/register",
        json={
            "username": f"newuser_{unique_id}",
            "email": f"newuser_{unique_id}@gmail.com",
            "password": "password123"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "username" in data

    assert "email" in data

    assert data["is_active"] is True