import pytest
from fastapi.testclient import TestClient
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from app.controllers.sensor_data_controller import router
from unittest.mock import patch, MagicMock

@patch('app.services.sensor_data_service.SensorDataService.start_scheduler')
def test_scheduler_start(mock_start_scheduler, client, admin_auth_headers):
    mock_start_scheduler.return_value = MagicMock()
    response = client.post("/sensor_data/scheduler/start", headers=admin_auth_headers)
    assert response.status_code == 200
    assert response.json() == {"message": "Scheduler started successfully"}
    mock_start_scheduler.assert_called_once()

@patch('app.services.sensor_data_service.SensorDataService.stop_scheduler')
def test_scheduler_stop(mock_stop_scheduler, client, admin_auth_headers):
    mock_stop_scheduler.return_value = MagicMock()
    response = client.post("/sensor_data/scheduler/stop", headers=admin_auth_headers)
    assert response.status_code == 200
    assert response.json() == {"message": "Scheduler stopped successfully"}
    mock_stop_scheduler.assert_called_once()

@patch('app.services.sensor_data_service.SensorDataService.generate_sensor_data')
def test_generate_sensor_data(mock_generate_sensor_data, client, admin_auth_headers):
    mock_generate_sensor_data.return_value = MagicMock()
    response = client.post("/sensor_data/generate/1", headers=admin_auth_headers)
    assert response.status_code == 200
    mock_generate_sensor_data.assert_called_once_with(1)
