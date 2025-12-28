"""
Weather Lookup Tool

This tool fetches weather forecast data using the free Open-Meteo API.
No API key is required.
"""

import requests


def get_weather_forecast(latitude, longitude):
    """
    Fetch daily weather forecast for a given latitude and longitude.
    """
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "temperature_2m_max,temperature_2m_min,weathercode",
        "timezone": "auto"
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()
    return data.get("daily", {})


def format_weather(daily_weather, days=3):
    """
    Format weather data into a simple, readable structure.
    """
    formatted = []

    dates = daily_weather.get("time", [])
    max_temps = daily_weather.get("temperature_2m_max", [])
    min_temps = daily_weather.get("temperature_2m_min", [])

    for i in range(min(days, len(dates))):
        formatted.append({
            "day": f"Day {i + 1}",
            "date": dates[i],
            "max_temperature": max_temps[i],
            "min_temperature": min_temps[i]
        })

    return formatted


def get_city_weather(latitude, longitude, days=3):
    """
    Main function to get formatted weather forecast for a city.
    """
    daily_weather = get_weather_forecast(latitude, longitude)
    return format_weather(daily_weather, days)
