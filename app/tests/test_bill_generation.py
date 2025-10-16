import pytest
from fastapi.testclient import TestClient
from app.main import app

def test_get_bills_schedule(client, admin_auth_headers):
    response = client.post("/bill/bills/schedule", headers=admin_auth_headers)
    assert response.status_code == 200
    assert response.json() == {"message": "Monthly bill generation scheduler started successfully"}