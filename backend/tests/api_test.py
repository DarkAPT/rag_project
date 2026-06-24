import pytest
from fastapi.testclient import TestClient

from src.schemas import RAG_Request
from src.main import app

books = [
    "Все книги",
    "Анна Каренина",
    "Преступление и наказание",
    "Война и мир"
]

@pytest.fixture
def client():
    with TestClient(app) as client:
        yield client

def test_health(client):
    response = client.get("/api/health")
    data = response.json()
    
    assert response.status_code == 200
    
    assert data["status"] == "ok"
    
    assert data["chunks_indexed"] > 0
    
def test_ask(client):
    test_doc = RAG_Request(
        question="Как звали отца Андрея Болконского?"
    )
    response = client.post("/api/request", json=test_doc.model_dump())
    
    assert response.status_code == 200
    
    assert "Я не знаю" not in response.json()["message"]
    
def test_books(client):
    response = client.get("/api/books")
    
    assert response.status_code == 200
    
    assert response.json() == books
    
def test_empty(client):
    test_doc = RAG_Request(
        question=""
    )
    response = client.post("/api/request", json=test_doc.model_dump())
    
    assert response.status_code == 422
    
def test_hits(client):
    test_doc = RAG_Request(
        question="Как звали отца Андрея Болконского?"
    )
    response = client.post("/api/request", json=test_doc.model_dump())
    
    assert response.status_code == 200
    
    data = response.json()

    assert "hits" in data

    hits = data["hits"]

    assert isinstance(hits, list)
    assert len(hits) > 0
    
    hit = hits[0]

    assert "source" in hit
    assert "score" in hit
    assert "text" in hit