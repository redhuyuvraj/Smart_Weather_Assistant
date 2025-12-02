from app.utils.weather_api import get_weather_by_city


def get_weather_insights(location: str) -> dict:
    """Return a normalized weather dict for the location."""
    return get_weather_by_city(location)
