# Note API

A lightweight RESTful Notes API built with FastAPI, SQLAlchemy, and PostgreSQL. The project demonstrates CRUD fundamentals, token-based authentication, database integration, automated testing, and Docker containerization.

## Features

- Create notes with title and text
- Retrieve all notes
- PostgreSQL database integration
- SQLAlchemy ORM
- Bearer token authentication
- Environment-based configuration
- Automated tests with pytest
- Docker support

## Tech Stack

- **Language:** Python 3.13
- **Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Database Driver:** Psycopg 3
- **Authentication:** HTTP Bearer Token
- **Testing:** Pytest, HTTPX
- **Code Quality:** Ruff
- **Containerization:** Docker

## Project Structure

```text
note-api/
├── tests/
│   └── test_notes.py
├── .gitignore
├── auth.py
├── database.py
├── Dockerfile
├── main.py
├── models.py
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
└── schemas.py
```

## Installation and Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/alvanoghlu/note-api.git
cd note-api
```

### 2. Create a virtual environment

```bash
py -3.13 -m venv .venv
```

Activate it:

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements-dev.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/note_db
NOTE_API_TOKEN=your-secret-token
```

Replace `YOUR_PASSWORD` with your PostgreSQL password.

### 5. Run the application

```bash
python -m uvicorn main:app --reload
```

API documentation:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Running with Docker

Build the Docker image:

```bash
docker build -t note-api .
```

Create a `.env.docker` file with your database connection and token:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@host.docker.internal:5432/note_db
NOTE_API_TOKEN=your-secret-token
```

Run the container:

```bash
docker run --rm -p 8000:8000 --env-file .env.docker note-api
```

The API will be available at:

http://localhost:8000/docs

**Note:** The PostgreSQL database must be accessible from the Docker container.

## API Endpoints

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| POST | `/notes` | Create a new note | Not required |
| GET | `/notes` | Retrieve all notes | Bearer Token |

### Create a Note

**POST** `/notes`

Request body:

```json
{
  "title": "My First Note",
  "text": "This is my first note."
}
```

### Retrieve All Notes

**GET** `/notes`

Include the following header:

```text
Authorization: Bearer your-secret-token
```

Requests without a valid token receive `401 Unauthorized`.

## Authentication

The API uses HTTP Bearer Token authentication to protect the notes retrieval endpoint.

The token is configured through the `NOTE_API_TOKEN` environment variable.

## Running Tests

Run the automated test suite:

```bash
python -m pytest -v
```

The test suite covers:

- Successful note creation
- Retrieving notes with a valid token
- Unauthorized access without a token

## Code Quality

Check code quality:

```bash
python -m ruff check .
```

Check formatting:

```bash
python -m ruff format --check .
```

---

**Note API** — A practical FastAPI project demonstrating REST API development, database integration, authentication, testing, and Docker fundamentals.