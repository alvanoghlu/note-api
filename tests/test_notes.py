from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from auth import API_TOKEN
from database import Base, get_db
from main import app

test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False,
)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

Base.metadata.create_all(bind=test_engine)

client = TestClient(app)


def test_create_note():
    response = client.post(
        "/notes",
        json={
            "title": "Test Note",
            "text": "This is a test note.",
        },
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Test Note"


def test_get_notes_with_token():
    response = client.get(
        "/notes",
        headers={"Authorization": f"Bearer {API_TOKEN}"},
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_notes_without_token():
    response = client.get("/notes")

    assert response.status_code == 401
