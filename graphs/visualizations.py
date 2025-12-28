



import json
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Travel Analytics", layout="centered")

st.title("📊 Travel Planning Analytics Dashboard")

# Load Data
with open("data/flights.json") as f:
    flights = json.load(f)

with open("data/hotels.json") as f:
    hotels = json.load(f)

flights_df = pd.DataFrame(flights)
hotels_df = pd.DataFrame(hotels)

# -----------------------------
st.subheader("Graph 1: Flight Price Comparison")

fig1, ax1 = plt.subplots()
ax1.bar(flights_df["airline"], flights_df["price"])
ax1.set_xlabel("Airline")
ax1.set_ylabel("Price (₹)")
ax1.set_title("Flight Price Comparison")
st.pyplot(fig1)

# -----------------------------
st.subheader("Graph 2: Hotel Price vs Star Rating")

fig2, ax2 = plt.subplots()
ax2.scatter(hotels_df["stars"], hotels_df["price_per_night"])
ax2.set_xlabel("Star Rating")
ax2.set_ylabel("Price per Night (₹)")
ax2.set_title("Hotel Price vs Star Rating")
st.pyplot(fig2)

# -----------------------------
st.subheader("Graph 3: Trip Budget Breakdown")

flight_cost = flights_df["price"].min()
hotel_cost = hotels_df["price_per_night"].min() * 3
food_cost = 2500
local_travel = 1200

labels = ["Flights", "Hotel", "Food", "Local Travel"]
costs = [flight_cost, hotel_cost, food_cost, local_travel]

fig3, ax3 = plt.subplots()
ax3.pie(costs, labels=labels, autopct="%1.1f%%", startangle=140)
ax3.set_title("Trip Budget Breakdown")
st.pyplot(fig3)

# -----------------------------
st.subheader("Graph 4: Day-wise Itinerary Distribution")

days = ["Day 1", "Day 2", "Day 3"]
activities = [3, 4, 2]

fig4, ax4 = plt.subplots()
ax4.plot(days, activities, marker="o")
ax4.set_xlabel("Trip Day")
ax4.set_ylabel("Number of Activities")
ax4.set_title("Day-wise Itinerary Activity Distribution")
st.pyplot(fig4)
