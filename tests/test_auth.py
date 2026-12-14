from app.core.security import decode_access_token

EMAIL = "me@example.com"
PASSWORD = "longenough"


def register(client, email=EMAIL, password=PASSWORD):
    return client.post("/auth/register", json={"email": email, "password": password})


def login(client, email=EMAIL, password=PASSWORD):
    return client.post("/auth/login", data={"username": email, "password": password})


def test_register_creates_user(client):
    response = register(client)

    assert response.status_code == 201
    body = response.json()
    assert body["email"] == EMAIL
    assert "id" in body


def test_register_never_returns_password(client):
    body = register(client).json()

    assert "password" not in body
    assert "hashed_password" not in body


def test_register_duplicate_email_returns_409(client):
    register(client)

    response = register(client)

    assert response.status_code == 409


def test_register_duplicate_ignores_email_case(client):
    register(client, email="me@example.com")

    response = register(client, email="ME@Example.com")

    assert response.status_code == 409


def test_register_rejects_invalid_email(client):
    response = register(client, email="not-an-email")

    assert response.status_code == 422


def test_register_rejects_short_password(client):
    response = register(client, password="short")

    assert response.status_code == 422


def test_login_returns_token_for_the_user(client):
    user = register(client).json()

    response = login(client)

    assert response.status_code == 200
    body = response.json()
    assert body["token_type"] == "bearer"
    assert decode_access_token(body["access_token"]) == user["id"]


def test_login_wrong_password_returns_401(client):
    register(client)

    response = login(client, password="wrong-password")

    assert response.status_code == 401


def test_login_unknown_email_returns_401(client):
    response = login(client, email="nobody@example.com")

    assert response.status_code == 401