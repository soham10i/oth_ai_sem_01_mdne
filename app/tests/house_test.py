import pytest
from fastapi.testclient import TestClient
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from app.controllers.house_controller import router
from app.models.house import HouseCreate
from unittest.mock import patch, MagicMock

@patch('app.services.house_service.create_house')
def test_add_house(mock_create_house, client, auth_headers):
    mock_create_house.return_value = MagicMock()
    house_data = {
        "name": "Test House",
        "address": "123 Test St",
        "owner_id": 1
    }
    response = client.post("/houses/add", json=house_data, headers=auth_headers)
    assert response.status_code == 201
    mock_create_house.assert_called_once()

@patch('app.services.house_service.get_houses')
def test_fetch_all_houses(mock_get_houses, client, admin_auth_headers):
    mock_get_houses.return_value = [MagicMock()]
    response = client.get("/houses/fetchAll", headers=admin_auth_headers)
    assert response.status_code == 200
    mock_get_houses.assert_called_once()

@patch('app.services.house_service.get_houses_by_owner')
def test_fetch_houses_by_owner(mock_get_houses_by_owner, client, auth_headers):
    mock_get_houses_by_owner.return_value = [MagicMock()]
    response = client.get("/houses/fetch/owner", params={"owner_id": 1}, headers=auth_headers)
    assert response.status_code == 200
    mock_get_houses_by_owner.assert_called_once_with(1)

@patch('app.services.house_service.update_house')
def test_update_house_details(mock_update_house, client, admin_auth_headers):
    mock_update_house.return_value = MagicMock()
    house_data = {
        "name": "Updated House",
        "address": "123 Updated St",
        "owner_id": 1
    }
    response = client.put("/houses/update", json=house_data, headers=admin_auth_headers)
    assert response.status_code == 200
    mock_update_house.assert_called_once()

@patch('app.services.house_service.delete_house')
def test_delete_house_details(mock_delete_house, client, admin_auth_headers):
    mock_delete_house.return_value = MagicMock()
    response = client.delete("/houses/delete", params={"house_id": 1}, headers=admin_auth_headers)
    assert response.status_code == 200
    mock_delete_house.assert_called_once_with(1)

@patch('app.services.house_service.get_house_by_id')
def test_fetch_house(mock_get_house_by_id, client, auth_headers):
    mock_get_house_by_id.return_value = MagicMock()
    response = client.get("/houses/fetch", params={"house_id": 1}, headers=auth_headers)
    assert response.status_code == 200
    mock_get_house_by_id.assert_called_once_with(1)
