from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_assessment_returns_category():
    payload = {"age_group":"25-34","brushing":"twice_or_more","sugar":"low","dental_visit":"within_6_months","gum_bleeding":False,"tooth_pain":False}
    response = client.post("/api/assess", json=payload)
    assert response.status_code == 200
    assert response.json()["category"] == "Lower"

def test_invalid_age_is_rejected():
    payload = {"age_group":"12","brushing":"once","sugar":"high","dental_visit":"never","gum_bleeding":True,"tooth_pain":False}
    response = client.post("/api/assess", json=payload)
    assert response.status_code == 422
