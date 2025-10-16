import pytest
from fastapi.testclient import TestClient
from app.main import app

def test_share_event(client, auth_headers):
    response = client.post("/calender_event_share/events/share", json={
        "event_id": 1,
        "shared_with_user_id": 2,
        "share_access_level": "view"
    }, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["message"] == "Event shared successfully"

def test_get_shared_events(client, auth_headers):
    response = client.get("/calender_event_share/events/shared", params={"user_id": 2}, headers=auth_headers)
    assert response.status_code == 200
    assert "shared_events" in response.json()

def test_update_share_access(client, auth_headers):
    response = client.put("/calender_event_share/events/share/1", json={"share_access_level": "edit"}, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["message"] == "Share access level updated successfully"
