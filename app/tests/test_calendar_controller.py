import pytest
from fastapi.testclient import TestClient
from app.main import app

def test_create_calendar(client, auth_headers):
    response = client.post("/calendar/calendars", json={"user_id": 1, "calendar_name": "Work", "description": "Work calendar"}, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["message"] == "Calendar created successfully"

def test_get_calendars(client, auth_headers):
    response = client.get("/calendar/calendars", params={"user_id": 1}, headers=auth_headers)
    assert response.status_code == 200
    assert "calendars" in response.json()

def test_delete_calendar(client, auth_headers):
    response = client.delete("/calendar/calendars/1", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["message"] == "Calendar deleted successfully"
