from fastapi.testclient import TestClient

from app.main import app


def test_home_get():
    client = TestClient(app)
    r = client.get("/")
    assert r.status_code == 200


def test_api_advice_json():
    payload = {
        "location": "Pune",
        "plan": "Dinner outside tonight",
        "mood": "tired",
        "health_condition": "none"
    }
    client = TestClient(app)
    r = client.post("/api/advice", json=payload)
    assert r.status_code == 200
    body = r.json()
    assert "weather" in body
    assert "lifestyle" in body
    assert "health" in body
    assert "mood" in body
    assert "planner" in body
