"""
Flight Search Tool

This tool reads flight data from a JSON file and selects the
cheapest available flight between a given source and destination.
"""

import json
from pathlib import Path


def load_flight_data():
    """
    Load flight data from flights.json file.
    Returns a list of flight records.
    """
    data_path = Path(__file__).resolve().parent.parent / "data" / "flights.json"

    with open(data_path, "r", encoding="utf-8") as file:
        flights = json.load(file)

    return flights


def filter_flights(source, destination):
    """
    Filter flights based on source and destination.
    """
    flights = load_flight_data()

    matching_flights = [
        flight for flight in flights
        if flight.get("source").lower() == source.lower()
        and flight.get("destination").lower() == destination.lower()
    ]

    return matching_flights


def select_cheapest_flight(source, destination):
    """
    Select the cheapest flight from filtered results.
    """
    flights = filter_flights(source, destination)

    if not flights:
        return {
            "message": "No flights available for the selected route."
        }

    cheapest_flight = min(flights, key=lambda x: x.get("price", float("inf")))

    return {
        "airline": cheapest_flight.get("airline"),
        "source": cheapest_flight.get("source"),
    }