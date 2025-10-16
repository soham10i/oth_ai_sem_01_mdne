import pytest
from fastapi.testclient import TestClient
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from app.controllers.residents_controller import router
from unittest.mock import patch, MagicMock

@patch('app.services.residents_service.create_resident')
def test_add_resident(mock_create_resident, client, auth_headers):
    mock_create_resident.return_value = MagicMock()
    resident_data = {
        "name": "Test Resident",
        "email": "test@example.com",
        "house_id": 1
    }
    response = client.post("/residents/add", json=resident_data, headers=auth_headers)
    assert response.status_code == 201
    mock_create_resident.assert_called_once()

@patch('app.services.residents_service.get_residents')
def test_fetch_all_residents(mock_get_residents, client, admin_auth_headers):
    mock_get_residents.return_value = [MagicMock()]
    response = client.get("/residents/fetchAll", headers=admin_auth_headers)
    assert response.status_code == 200
    mock_get_residents.assert_called_once()

@patch('app.services.residents_service.get_residents_by_house')
def test_fetch_residents_by_house(mock_get_residents_by_house, client, auth_headers):
    mock_get_residents_by_house.return_value = [MagicMock()]
    response = client.get("/residents/fetch/house", params={"house_id": 1}, headers=auth_headers)
    assert response.status_code == 200
    mock_get_residents_by_house.assert_called_once_with(1)

@patch('app.services.residents_service.update_resident')
def test_update_resident_details(mock_update_resident, client, auth_headers):
    mock_update_resident.return_value = MagicMock()
    resident_data = {
        "name": "Updated Resident",
        "email": "updated@example.com",
        "house_id": 1
    }
    response = client.put("/residents/update", json=resident_data, headers=auth_headers)
    assert response.status_code == 200
    mock_update_resident.assert_called_once()

@patch('app.services.residents_service.delete_resident')
def test_delete_resident_details(mock_delete_resident, client, admin_auth_headers):
    mock_delete_resident.return_value = MagicMock()
    response = client.delete("/residents/delete", params={"resident_id": 1}, headers=admin_auth_headers)
    assert response.status_code == 200
    mock_delete_resident.assert_called_once_with(1)

@patch('app.services.residents_service.get_resident_by_id')
def test_fetch_resident(mock_get_resident_by_id, client, auth_headers):
    mock_get_resident_by_id.return_value = MagicMock()
    response = client.get("/residents/fetch", params={"resident_id": 1}, headers=auth_headers)
    assert response.status_code == 200
    mock_get_resident_by_id.assert_called_once_with(1)
