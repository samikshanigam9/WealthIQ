from fastapi.testclient import TestClient

from backend.main import app


client = TestClient(app)


def test_root():

    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["application"] == "WealthIQ"


def test_health():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_database_health():

    response = client.get("/health/database")

    assert response.status_code == 200


def test_list_events():

    response = client.get("/api/v1/events")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_invalid_event():

    response = client.post(
        "/api/v1/events",
        json={
            "company_name": "Test Company",
            "event_name": "Invalid Event",
            "event_type": "invalid"
        }
    )

    assert response.status_code == 422


def test_invalid_pagination():

    response = client.get(
        "/api/v1/events?limit=1000"
    )

    assert response.status_code == 422
