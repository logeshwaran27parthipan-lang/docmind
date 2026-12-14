import uuid


def make_document(client, headers, title="Test title", content="Test content"):
    return client.post(
        "/documents", json={"title": title, "content": content}, headers=headers
    )


def test_documents_require_login(client):
    assert client.get("/documents").status_code == 401
    assert client.post("/documents", json={"title": "x", "content": "y"}).status_code == 401


def test_create_document(client, auth_headers):
    response = make_document(client, auth_headers)

    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "Test title"
    assert body["summary"] is None
    assert "id" in body
    assert "created_at" in body


def test_create_document_rejects_empty_title(client, auth_headers):
    response = make_document(client, auth_headers, title="")

    assert response.status_code == 422


def test_list_starts_empty(client, auth_headers):
    response = client.get("/documents", headers=auth_headers)

    assert response.status_code == 200
    assert response.json() == []


def test_list_returns_newest_first(client, auth_headers):
    make_document(client, auth_headers, title="older")
    make_document(client, auth_headers, title="newer")

    response = client.get("/documents", headers=auth_headers)

    titles = [doc["title"] for doc in response.json()]
    assert titles == ["newer", "older"]


def test_get_document(client, auth_headers):
    created = make_document(client, auth_headers).json()

    response = client.get(f"/documents/{created['id']}", headers=auth_headers)

    assert response.status_code == 200
    assert response.json()["id"] == created["id"]


def test_get_missing_document_returns_404(client, auth_headers):
    response = client.get(f"/documents/{uuid.uuid4()}", headers=auth_headers)

    assert response.status_code == 404


def test_get_with_invalid_id_returns_422(client, auth_headers):
    response = client.get("/documents/not-a-uuid", headers=auth_headers)

    assert response.status_code == 422


def test_list_rejects_too_large_limit(client, auth_headers):
    response = client.get("/documents?limit=1000", headers=auth_headers)

    assert response.status_code == 422


def test_list_shows_only_my_documents(client, auth_headers, other_auth_headers):
    make_document(client, auth_headers, title="mine")
    make_document(client, other_auth_headers, title="theirs")

    response = client.get("/documents", headers=auth_headers)

    assert [doc["title"] for doc in response.json()] == ["mine"]


def test_cannot_read_someone_elses_document(client, auth_headers, other_auth_headers):
    theirs = make_document(client, other_auth_headers).json()

    response = client.get(f"/documents/{theirs['id']}", headers=auth_headers)

    assert response.status_code == 404