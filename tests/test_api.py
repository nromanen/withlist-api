import uuid

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data


def test_register_create_and_read_wishlist():
    unique_email = f"ci_{uuid.uuid4().hex[:8]}@example.com"
    password = "StrongPassword123!"

    register_resp = client.post(
        "/register",
        json={
            "email": unique_email,
            "full_name": "CI Test User",
            "password": password,
        },
    )
    assert register_resp.status_code == 200
    user_data = register_resp.json()
    assert user_data["email"] == unique_email
    assert "id" in user_data

    token_resp = client.post(
        "/token",
        data={"username": unique_email, "password": password},
    )
    assert token_resp.status_code == 200
    token = token_resp.json()["access_token"]

    wishlist_title = f"Birthday List {uuid.uuid4().hex[:6]}"
    create_resp = client.post(
        "/wishlists",
        json={"title": wishlist_title, "description": "Created during CI integration test"},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert create_resp.status_code == 200
    created = create_resp.json()
    assert created["title"] == wishlist_title
    assert created["user_id"] == user_data["id"]

    list_resp = client.get("/wishlists")
    assert list_resp.status_code == 200
    wishlists = list_resp.json()
    assert any(w["id"] == created["id"] and w["title"] == wishlist_title for w in wishlists)
