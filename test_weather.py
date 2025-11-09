# test_weather_app.py
from app import get_weather

def test_known_city():
    assert get_weather("Chennai") == 34
    assert get_weather("Bangalore") == 28

def test_unknown_city():
    assert get_weather("London") == "City not found"
