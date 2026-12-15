# DocMind

A document API with user accounts, built to learn AI engineering one layer at a time. Each user can store documents and only ever sees their own. AI features (summaries, search, Q&A) are planned next.

## Stack

Python 3.12, FastAPI, PostgreSQL 16 (Docker), SQLAlchemy, Alembic, Pydantic, JWT auth with Argon2 password hashing, pytest.

## Architecture

Route (HTTP only) -> Service (business rules) -> Repository (queries) -> Postgres

The ownership filter lives inside the repository queries, so no route can forget it. A document that belongs to someone else returns 404, never 403.

## Run it locally (Windows PowerShell)

1. Start the database:

   ```powershell
   docker compose up -d
   ```

2. Create the virtual environment and install packages:

   ```powershell
   py -3.12 -m venv venv
   venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. Create your `.env` from the template, then fill in the values. Run this only if you don't have a `.env` yet, because it silently overwrites an existing one:
   ```powershell
   Copy-Item .env.example .env
   ```

   Generate a secret key and paste it as `SECRET_KEY`:

   ```powershell
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

4. Create the tables and start the server:

   ```powershell
   alembic upgrade head
   uvicorn app.main:app --reload
   ```

Interactive API docs: http://127.0.0.1:8000/docs

## Tests

```powershell
pytest
```

Tests use a separate `docmind_test` database inside the same Postgres container.

Create the test database once, before the first run:

```powershell
docker exec docmind-db psql -U docmind -d docmind -c "CREATE DATABASE docmind_test;"
```

## Endpoints

| Method | Path | What it does |
| --- | --- | --- |
| POST | /auth/register | Create an account |
| POST | /auth/login | Get an access token |
| GET | /auth/me | Current user |
| POST | /documents | Create a document |
| GET | /documents | List my documents |
| GET | /documents/{id} | Read one of my documents |
| PATCH | /documents/{id} | Update title and/or content |
| DELETE | /documents/{id} | Delete a document |
| GET | /health | Health check |

## Notes

My own write-ups of what I learned are in the `notes/` folder.