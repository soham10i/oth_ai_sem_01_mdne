import pytest
from fastapi.testclient import TestClient
from app.main import app

def test_create_event(client, auth_headers):
    response = client.post("/calender_event/events", json={
        "calendar_id": 1,
        "event_title": "Meeting",
        "start_datetime": "2023-10-10T09:00:00",
        "end_datetime": "2023-10-10T10:00:00",
        "is_recurring": False,
        "access_level": "private",
        "event_description": "Team meeting"
    }, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["message"] == "Event created successfully"

def test_get_events(client, auth_headers):
    response = client.get("/calender_event/events", params={"calendar_id": 1}, headers=auth_headers)
    assert response.status_code == 200
    assert "events" in response.json()

def test_delete_event(client, auth_headers):
    response = client.delete("/calender_event/events/1", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["message"] == "Event deleted successfully"
