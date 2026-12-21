from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_public_council():
    response = client.get("/api/council")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_membership_validation():
    response = client.post("/api/membership", json={"full_name": "", "phone": "123", "lga": "Dutse"})
    assert response.status_code == 422


def test_login():
    response = client.post(
        "/api/auth/login",
        json={"email": "admin@jigawapdp.org", "password": "ChangeMe123!"},
    )
    assert response.status_code == 200
    assert response.json()["access_token"]
