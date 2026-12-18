from fastapi.testclient import TestClient
from fastapi_app.main import app

client = TestClient(app)

PATIENT = {"age":57,"sex":1,"bmi":25.6,"systolic_bp":118,"diastolic_bp":87,"fasting_glucose":100,"hba1c":4.7,"fasting_insulin":22.1,"total_cholesterol":160,"hdl":51,"ldl":30,"triglycerides":107,"smoker":0,"physically_active":1,"family_history_diabetes":0}

def test_root():
    response = client.get("/")
    assert response.status_code == 200

def test_health():
    assert client.get("/health").status_code in (200, 503)

def test_model_info_or_missing_artifacts():
    assert client.get("/model").status_code in (200, 503)

def test_invalid_value_returns_422():
    data = {**PATIENT, "bmi": -2}
    assert client.post("/predict", json=data).status_code == 422

def test_missing_field_returns_422():
    data = {key: value for key, value in PATIENT.items() if key != "family_history_diabetes"}
    assert client.post("/predict", json=data).status_code == 422

def test_valid_payload_is_accepted_or_model_unavailable():
    assert client.post("/predict", json=PATIENT).status_code in (200, 503)
