from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_token_creation():
    client.post("/auth/register", json={
 "nombre": "Levi",
  "email": "levi@ejemplo.com",
  "password": "1234"
    })

    response = client.post("/auth/login", json={
        "email": "levi@ejemplo.com",
        "password": "1234"
    })
    data = response.json()
    assert response.status_code == 200
    assert "access_token" in data
