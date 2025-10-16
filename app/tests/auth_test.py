import pytest
from fastapi.testclient import TestClient
import sys
import os
from sqlalchemy.orm import Session
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from app.main import app
from unittest.mock import patch, MagicMock
from app.database.connection import get_db
from app.models.user import UserCreate
from app.services.auth_service import create_user


def test_register_user(client):
    user_data = {
        "username": "newuser",
        "firstname": "New",
        "lastname": "User",
        "dob": "1995-01-01",
        "email": "newuser@example.com",
        "password": "password",
        "user_type": "resident"
    }
    response = client.post("/auth/register", json=user_data)
    assert response.status_code == 200
    assert response.json()["email"] == "newuser@example.com"

def test_register_existing_user(client, test_user):
    user_data = {
        "username": "testuser",
        "firstname": "Test",
        "lastname": "User",
        "dob": "1990-01-01",
        "email": "testuser@example.com",
        "password": "password",
        "user_type": "resident"
    }
    response = client.post("/auth/register", json=user_data)
    assert response.status_code == 400
    assert response.json()["detail"] == "Email already registered"

def test_login_user(client, test_user):
    login_data = {
        "email": "testuser@example.com",
        "password": "password"
    }
    response = client.post("/auth/login", json=login_data)
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert "refresh_token" in response.json()

def test_login_invalid_user(client):
    login_data = {
        "email": "invaliduser@example.com",
        "password": "password"
    }
    response = client.post("/auth/login", json=login_data)
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid email or password"

def test_login_invalid_password(client, test_user):
    login_data = {
        "email": "testuser@example.com",
        "password": "wrongpassword"
    }
    response = client.post("/auth/login", json=login_data)
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid email or password"
