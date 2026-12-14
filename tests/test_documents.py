import uuid


def make_document(client, title="Test title", content="Test content"):
    return client.post("/documents", json={"title": title, "content": content})


def test_create_document(client):
    response = make_document(client)

    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "Test title"
    assert body["summary"] is None
    assert "id" in body
    assert "created_at" in body


def test_create_document_rejects_empty_title(client):
    response = make_document(client, title="")

    assert response.status_code == 422


def test_list_starts_empty(client):
    response = client.get("/documents")

    assert response.status_code == 200
    assert response.json() == []


def test_list_returns_newest_first(client):
    make_document(client, title="older")
    make_document(client, title="newer")

    response = client.get("/documents")

    titles = [doc["title"] for doc in response.json()]
    assert titles == ["newer", "older"]


def test_get_document(client):
    created = make_document(client).json()

    response = client.get(f"/documents/{created['id']}")

    assert response.status_code == 200
    assert response.json()["id"] == created["id"]


def test_get_missing_document_returns_404(client):
    response = client.get(f"/documents/{uuid.uuid4()}")

    assert response.status_code == 404


def test_get_with_invalid_id_returns_422(client):
    response = client.get("/documents/not-a-uuid")

    assert response.status_code == 422


def test_list_rejects_too_large_limit(client):
    response = client.get("/documents?limit=1000")

    assert response.status_code == 422