import pytest
from unittest.mock import patch, MagicMock
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from app.controllers.sensor_data_controller import generate_sensor_data_periodically
from app.services.sensor_data_service import SensorDataService

from app.services.sensor_data_service import SensorDataService
from app.controllers.sensor_data_controller import generate_sensor_data_periodically
from unittest.mock import MagicMock

@patch('app.services.sensor_data_service.periodic_generate_sensor_data_for_house')
@patch('app.services.sensor_data_service.SensorDataService.fetch_all_house_ids', new_callable=MagicMock)
def test_generate_sensor_data_periodically(mock_fetch_all_house_ids, mock_periodic_generate_sensor_data_for_house):
    # Mock the return value of fetch_all_house_ids
    mock_fetch_all_house_ids.return_value = [1, 2]
    
    # Create a mock service instance
    mock_service = MagicMock()
    mock_service.fetch_all_house_ids = mock_fetch_all_house_ids

    # Call the function
    generate_sensor_data_periodically(service=mock_service)
    
    # Assert that fetch_all_house_ids was called once
    mock_fetch_all_house_ids.assert_called_once()
    
    # Assert that periodic_generate_sensor_data_for_house was called for each house_id
    assert mock_periodic_generate_sensor_data_for_house.call_count == 2
    mock_periodic_generate_sensor_data_for_house.assert_any_call(1)
    mock_periodic_generate_sensor_data_for_house.assert_any_call(2)
