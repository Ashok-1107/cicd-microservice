import pytest
from fastapi.testclient import TestClient
from app.main import app, db

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_db():
    """Clear in-memory DB before each test."""
    db.clear()
    yield
    db.clear()


# ── Health Check ──────────────────────────────────────────

def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


# ── Create User ───────────────────────────────────────────

def test_create_user_success():
    response = client.post("/users", json={
        "name": "Ashok",
        "email": "ashok@example.com",
        "bio": "Backend Developer"
    })
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Ashok"
    assert data["email"] == "ashok@example.com"
    assert "id" in data


def test_create_user_invalid_email():
    response = client.post("/users", json={
        "name": "Ashok",
        "email": "not-an-email"
    })
    assert response.status_code == 422


# ── Get User ──────────────────────────────────────────────

def test_get_user_success():
    create = client.post("/users", json={
        "name": "Ashok",
        "email": "ashok@example.com"
    })
    user_id = create.json()["id"]

    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Ashok"


def test_get_user_not_found():
    response = client.get("/users/nonexistent-id")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


# ── List Users ────────────────────────────────────────────

def test_list_users_empty():
    response = client.get("/users")
    assert response.status_code == 200
    assert response.json()["count"] == 0


def test_list_users_with_data():
    client.post("/users", json={"name": "Ashok", "email": "a@example.com"})
    client.post("/users", json={"name": "Raj", "email": "r@example.com"})

    response = client.get("/users")
    assert response.json()["count"] == 2


# ── Update User ───────────────────────────────────────────

def test_update_user_success():
    create = client.post("/users", json={
        "name": "Ashok",
        "email": "ashok@example.com"
    })
    user_id = create.json()["id"]

    response = client.put(f"/users/{user_id}", json={
        "name": "Ashok Updated",
        "email": "ashok@example.com"
    })
    assert response.status_code == 200
    assert response.json()["name"] == "Ashok Updated"


def test_update_user_not_found():
    response = client.put("/users/nonexistent-id", json={
        "name": "Test",
        "email": "test@example.com"
    })
    assert response.status_code == 404


# ── Delete User ───────────────────────────────────────────

def test_delete_user_success():
    create = client.post("/users", json={
        "name": "Ashok",
        "email": "ashok@example.com"
    })
    user_id = create.json()["id"]

    response = client.delete(f"/users/{user_id}")
    assert response.status_code == 200

    # Verify deleted
    get_response = client.get(f"/users/{user_id}")
    assert get_response.status_code == 404


def test_delete_user_not_found():
    response = client.delete("/users/nonexistent-id")
    assert response.status_code == 404
