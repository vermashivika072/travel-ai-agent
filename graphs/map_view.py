import json
import pandas as pd
import streamlit as st

def show_places_map():
    # Load places data
    with open("data/places.json", "r", encoding="utf-8") as f:
        places = json.load(f)

    # City-wise default coordinates
    city_coords = {
        "Delhi": (28.6139, 77.2090),
        "Mumbai": (19.0760, 72.8777),
        "Goa": (15.2993, 74.1240),
        "Bangalore": (12.9716, 77.5946),
        "Chennai": (13.0827, 80.2707),
        "Hyderabad": (17.3850, 78.4867),
        "Kolkata": (22.5726, 88.3639),
        "Jaipur": (26.9124, 75.7873),
    }

    data = []
    for p in places:
        lat, lon = city_coords.get(p["city"], (20.5937, 78.9629))
        data.append({
            "lat": lat,
            "lon": lon,
            "name": p["name"],
            "city": p["city"],
            "rating": p["rating"]
        })

    df = pd.DataFrame(data)

    st.subheader("📍 Places Map")
    st.map(df)

