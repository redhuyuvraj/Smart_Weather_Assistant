from app.utils.weather_api import get_weather_by_city


def test_get_weather_by_city_basic():
    # Uses fallback data when WEATHER_API_KEY not set; ensure normalized keys exist
    data = get_weather_by_city("Pune")
    assert isinstance(data, dict)
    for k in ("city", "temp", "humidity", "weather", "wind_speed"):
        assert k in data
    assert data["city"] in ("Pune", "pune", "Pune")
