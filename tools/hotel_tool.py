"""
Hotel Recommendation Tool

This tool reads hotel data from a JSON file and recommends
the best hotel based on city, budget, and rating.
"""

import json
from pathlib import Path


def load_hotel_data():
    """
    Load hotel data from hotels.json file.
    Returns a list of hotel records.
    """
    data_path = Path(__file__).resolve().parent.parent / "data" / "hotels.json"

    with open(data_path, "r", encoding="utf-8") as file:
        hotels = json.load(file)

    return hotels


def filter_hotels(city, max_price=None, min_rating=0):
    """
    Filter hotels based on city, maximum price, and minimum rating.
    """
    hotels = load_hotel_data()

    filtered_hotels = []

    for hotel in hotels:
        if hotel.get("city").lower() == city.lower():
            if max_price is not None and hotel.get("price_per_night", 0) > max_price:
                continue
            if hotel.get("rating", 0) < min_rating:
                continue

            filtered_hotels.append(hotel)

    return filtered_hotels


def select_best_hotel(city, max_price=None, min_rating=0):
    """
    Select the best hotel based on highest rating and lowest price.
    """
    hotels = filter_hotels(city, max_price, min_rating)

    if not hotels:
        return {
            "message": "No hotels available for the selected city and budget."
        }

    # Sort by rating (descending) and price (ascending)
    best_hotel = sorted(
        hotels,
        key=lambda x: (-x.get("rating", 0), x.get("price_per_night", float("inf")))
    )[0]

    return {
        "hotel_name": best_hotel.get("name"),
        "city": best_hotel.get("city"),
        "rating": best_hotel.get("rating"),
        "price_per_night": best_hotel.get("price_per_night"),
        "amenities": best_hotel.get("amenities", [])
    }
