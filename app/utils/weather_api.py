"""Weather API helper.

Provides `get_weather_by_city` which uses OpenWeather when an API key is set,
and otherwise returns safe mocked data for local testing.
"""
import os
import requests


def get_weather_by_city(city: str) -> dict:
    key = os.getenv("WEATHER_API_KEY")
    if key:
        url = (
            "https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={key}&units=metric"
        )
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        data = r.json()
        return {
            "city": data.get("name", city),
            "temp": data.get("main", {}).get("temp"),
            "humidity": data.get("main", {}).get("humidity"),
            "weather": data.get("weather", [{}])[0].get("description", ""),
            "wind_speed": data.get("wind", {}).get("speed"),
        }

    # Fallback/mocked responses for local testing
    low_city = city.strip().lower()
    if "pune" in low_city:
        return {"city": "Pune", "temp": 24.0, "humidity": 78, "weather": "light rain", "wind_speed": 3.2}
    if "mumbai" in low_city:
        return {"city": "Mumbai", "temp": 28.0, "humidity": 70, "weather": "partly cloudy", "wind_speed": 4.0}

    # generic default
    return {"city": city, "temp": 22.0, "humidity": 60, "weather": "clear sky", "wind_speed": 2.5}
