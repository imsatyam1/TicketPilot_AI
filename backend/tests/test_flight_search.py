from datetime import date

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_flight_search_returns_mock_options() -> None:
    response = client.post(
        "/api/v1/flights/search",
        json={"origin": "sfo", "destination": "jfk", "departure_date": date(2027, 1, 15).isoformat()},
    )

    assert response.status_code == 200
    payload = response.json()
    assert len(payload["flights"]) == 2
    assert payload["flights"][0]["origin"] == "SFO"
    assert payload["flights"][0]["destination"] == "JFK"


def test_flight_search_rejects_invalid_airport_code() -> None:
    response = client.post(
        "/api/v1/flights/search",
        json={"origin": "SF", "destination": "JFK", "departure_date": "2027-01-15"},
    )

    assert response.status_code == 422
