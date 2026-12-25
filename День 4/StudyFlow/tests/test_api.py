import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db

test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSession = sessionmaker(bind=test_engine, autoflush=False, autocommit=False)

def override_get_db():
    Base.metadata.create_all(bind=test_engine)
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(autouse=True)
def clear_database():
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)
    yield

@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client

def test_create_and_read_task(client):
    response = client.post("/api/tasks", json={
        "title": "Тестовая задача", "description": "Проверка API", "priority": "high"
    })
    assert response.status_code == 201
    assert response.json()["title"] == "Тестовая задача"
    result = client.get("/api/tasks")
    assert result.status_code == 200
    assert len(result.json()) == 1

def test_validation_rejects_blank_title(client):
    response = client.post("/api/tasks", json={"title": "   ", "priority": "low"})
    assert response.status_code == 422

def test_update_delete_and_not_found(client):
    created = client.post("/api/tasks", json={"title": "Удалить меня"}).json()
    task_id = created["id"]
    updated = client.put(f"/api/tasks/{task_id}", json={
        "title": "Обновлено", "description": "", "priority": "medium", "completed": True
    })
    assert updated.status_code == 200
    assert updated.json()["completed"] is True
    assert client.delete(f"/api/tasks/{task_id}").status_code == 204
    assert client.delete(f"/api/tasks/{task_id}").status_code == 404

def test_filters_and_stats(client):
    client.post("/api/tasks", json={"title": "Купить книгу", "priority": "high"})
    item = client.post("/api/tasks", json={"title": "Прочитать Python", "priority": "low"}).json()
    client.put(f"/api/tasks/{item['id']}", json={
        "title": item["title"], "description": item["description"],
        "priority": item["priority"], "completed": True
    })
    assert len(client.get("/api/tasks?completed=true").json()) == 1
    assert len(client.get("/api/tasks?q=python").json()) == 1
    assert len(client.get("/api/tasks?priority=high").json()) == 1
    assert client.get("/api/stats").json() == {"total": 2, "completed": 1, "pending": 1}

def test_docs_available(client):
    assert client.get("/openapi.json").status_code == 200
