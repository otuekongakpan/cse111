import requests
from weather import get_data_from_api, parse_weather_data, format_weather_output, save_data_to_file
from pytest import approx
import pytest

def test_get_data_from_api():
    API_URL = "http://api.weatherapi.com/v1/current.json"
    key =  "21ddf7cc271f4b36b9b103624251210"
    q = "Lagos"  
    params = {
        "key": key,
        "q": q
    }
    response = requests.get(API_URL, params=params)
    assert response.status_code == 200

    city1 = "Lagos"
    city = city1.lower()
    data = get_data_from_api(key, city)

    assert "location" in data
    assert data["location"]["name"].lower() == "lagos"
    assert data["location"]["country"] == response.json()["location"]["country"]


def test_parse_weather_data():
    sample_data = {
        "location": {
            "name": "Lagos",
            "region": "Lagos",
            "country": "Nigeria",
            "lat": 6.45,
            "lon": 3.4,
            "tz_id": "Africa/Lagos",
            "localtime_epoch": 1696065600,
            "localtime": "2024-10-01 12:00"
        },
        "current": {
            "temp_c": 30.0,
            "condition": {
                "text": "Partly cloudy",
                "icon": "//cdn.weatherapi.com/weather/64x64/day/116.png",
                "code": 1003
            },
            "wind_kph": 15.0,
            "humidity": 70
        }
    }

    assert sample_data["location"]["name"] == "Lagos"
    assert sample_data["current"]["temp_c"] == 30.0
    assert sample_data["current"]["condition"]["text"] == "Partly cloudy"

    parsed_data = parse_weather_data(sample_data)

    assert parsed_data["location"] == "Lagos"
    assert parsed_data["temperature"] == 30.0
    assert parsed_data["condition"] == "Partly cloudy"


def test_format_weather_output():
    parsed_data = {
        "location": "Lagos",
        "temperature": 30.0,
        "condition": "Partly cloudy"
    }

    formatted_output = format_weather_output(parsed_data)
    expected_output = "Weather in Lagos: 30.0°C, Partly cloudy"
    assert formatted_output == expected_output

    empty_data = {}
    assert format_weather_output(empty_data) == "No data available"
def test_save_data_to_file():
    sample_data = {
        "location": "Lagos",
        "temperature": 30.0,
        "condition": "Partly cloudy"
    }
    filename = "test_weather_data.json"
    save_data_to_file(filename, sample_data)

    with open(filename, 'r') as file:
        import json
        loaded_data = json.load(file)
        assert loaded_data["location"] == "Lagos"
        assert loaded_data["temperature"] == 30.0
        assert loaded_data["condition"] == "Partly cloudy"

pytest.main(["-v", "--tb=line", "-rN", __file__])