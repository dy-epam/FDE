from fastapi.testclient import TestClient

from app import app


client = TestClient(app)


def test_root_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "Apex ETA Agent" in response.text


def test_healthcheck():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_run_pipeline_standard():
    response = client.post(
        "/run",
        json={
            "raw_message": "ETA for ORD-12345?",
            "scenario": "standard",
            "channel": "email",
            "customer_id": "CUST-001",
        },
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["response_draft"] is not None
    assert payload["halted_at"] is None


def test_run_pipeline_invalid_scenario():
    response = client.post(
        "/run",
        json={
            "raw_message": "ETA for ORD-12345?",
            "scenario": "unknown_scenario",
        },
    )
    assert response.status_code == 400
