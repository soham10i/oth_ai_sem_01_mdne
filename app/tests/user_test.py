import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from app.main import app
from app.database.connection import get_db
from app.models.user import User, UserCreate
from app.services.auth_service import create_user, create_access_token


def test_get_current_user_details(client, auth_headers):
    response = client.get("/users/profile", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["email"] == "testuser@example.com"

def test_update_current_user(client, auth_headers):
    update_data = {
        "username": "updateduser",
        "firstname": "Updated",
        "lastname": "User",
        "dob": "1990-01-01",
        "email": "updateduser@example.com",
        "password": "newpassword",
        "user_type": "resident"
    }
    response = client.put("/users/update", json=update_data, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["username"] == "updateduser"

def test_delete_current_user(client, admin_auth_headers):
    response = client.delete("/users/delete", headers=admin_auth_headers)
    assert response.status_code == 200
    assert response.json()["email"] == "adminuser@example.com"

def test_fetch_all_users(client, admin_auth_headers):
    response = client.get("/users/all", headers=admin_auth_headers)
    assert response.status_code == 200
    assert isinstance(response.json(), list)
