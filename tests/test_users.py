from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register_login():
    response = client.post("/auth/register", json={
  
  "nombre": "Levi",
  "email": "levi@ejemplo.com",
  "password": "1234"

    })
    assert response.status_code == 200
    assert response.json()["msg"] == "Usuario registrado"

    response = client.post("/auth/login", json={
        "email": "levi@ejemplo.com",
        "password": "1234"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()
