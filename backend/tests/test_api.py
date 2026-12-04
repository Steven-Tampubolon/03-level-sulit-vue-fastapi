from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    assert client.get("/health").json() == {"status": "ok"}

def test_visits_list():
    response = client.get("/api/visits")
    assert response.status_code == 200
    assert len(response.json()) >= 1
