from fastapi.testclient import TestClient

from app.main import app
from app.database import SessionLocal
from app.models import User, UserRole
from app.auth import hash_password
from sqlalchemy import select
from uuid import uuid4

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
    db = SessionLocal()
    password = "Test-Only-Password-123!"
    existing = db.scalar(select(User).where(User.email == "test-admin@example.com"))
    if existing is None:
        db.add(User(
            name="Test Administrator",
            email="test-admin@example.com",
            password_hash=hash_password(password),
            role=UserRole.SUPER_ADMIN.value,
        ))
        db.commit()
    db.close()
    response = client.post(
        "/api/auth/login",
        json={"email": "test-admin@example.com", "password": password},
    )
    assert response.status_code == 200
    assert response.json()["access_token"]
    assert response.json()["refresh_token"]


def test_refresh_token():
    password = "Test-Only-Password-123!"
    login = client.post(
        "/api/v1/auth/login",
        json={"email": "test-admin@example.com", "password": password},
    )
    assert login.status_code == 200
    refresh = login.json()["refresh_token"]
    response = client.post("/api/v1/auth/refresh", json={"refresh_token": refresh})
    assert response.status_code == 200
    assert response.json()["access_token"]


def test_membership_creation_and_duplicate():
    payload = {
        "full_name": "Test Supporter",
        "email": "supporter@example.com",
        "phone": f"080{uuid4().int % 100000000:08d}",
        "lga": "Dutse",
        "ward": "Test Ward",
    }
    first = client.post("/api/v1/memberships", json=payload)
    assert first.status_code == 201
    assert first.json()["reference"].startswith("MEM-")
    duplicate = client.post("/api/v1/memberships", json=payload)
    assert duplicate.status_code == 409
