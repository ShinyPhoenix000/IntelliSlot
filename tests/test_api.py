from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_post_schedule_valid():
    payload = {"candidate": "John Doe", "preferred_slots": ["2025-09-01T10:00:00"]}
    response = client.post("/schedule", json=payload)
    assert response.status_code == 200
    assert response.json().get("status") == "scheduled"

def test_post_schedule_invalid():
    payload = {"wrong_key": "oops"}
    response = client.post("/schedule", json=payload)
    assert response.status_code == 422

def test_get_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
