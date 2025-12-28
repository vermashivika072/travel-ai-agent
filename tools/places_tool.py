"""
Places Discovery Tool

This tool reads place/attraction data from a JSON file and
recommends top tourist places based on city, type, and rating.
"""

import json
from pathlib import Path


def load_places_data():
    """
    Load places data from places.json file.
    Returns a list of place records.
    """
    data_path = Path(__file__).resolve().parent.parent / "data" / "places.json"

    with open(data_path, "r", encoding="utf-8") as file:
        places = json.load(file)

    return places


def filter_places(city, place_type=None, min_rating=0):
    """
    Filter places based on city, type, and minimum rating.
    """
    places = load_places_data()

    filtered_places = []

    for place in places:
        if place.get("city").lower() != city.lower():
            continue

        if place_type and place.get("type", "").lower() != place_type.lower():
            continue

        if place.get("rating", 0) < min_rating:
            continue

        filtered_places.append(place)

    return filtered_places


def recommend_places(city, days=3, place_type=None, min_rating=0):
    """
    Recommend places based on trip duration.
    """
    places = filter_places(city, place_type, min_rating)

    if not places:
        return {
            "message": "No places found for the selected city."
        }

    # Sort places by rating (highest first)
    places = sorted(
        places,
        key=lambda x: x.get("rating", 0),
        reverse=True
    )

    # Simple logic: 2 places per day
    max_places = days * 2

    recommended = places[:max_places]

    return [
        {
            "name": place.get("name"),
            "type": place.get("type"),
            "rating": place.get("rating"),
            "description": place.get("description", "")
        }
        for place in recommended
    ]
