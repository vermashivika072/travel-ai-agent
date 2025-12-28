import streamlit as st
import json

from graphs.map_view import show_places_map
from tools.budget_tool import estimate_budget
from tools.route_finder import find_routes
from agent.chatbot import travel_chatbot

# ==================================================
# PAGE CONFIG (MUST BE FIRST)
# ==================================================
st.set_page_config(
    page_title="Travel AI Agent",
    page_icon="✈️",
    layout="wide"
)

# ==================================================
# SESSION STATE INIT
# ==================================================
if "story" not in st.session_state:
    st.session_state.story = ""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ==================================================
# LOAD DATA
# ==================================================
def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

flights = load_json("data/flights.json")
hotels = load_json("data/hotels.json")
places = load_json("data/places.json")

# ==================================================
# STYLES + ANIMATIONS
# ==================================================
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: #e5e7eb;
    font-family: 'Poppins', sans-serif;
    animation: fadeIn 1s ease-in-out;
}

@keyframes fadeIn {
    from {opacity:0; transform: translateY(10px);}
    to {opacity:1; transform: translateY(0);}
}

.card {
    background: linear-gradient(135deg,#1f2933,#111827);
    padding: 20px;
    border-radius: 16px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.4);
    transition: all 0.3s ease;
}

.card:hover {
    transform: translateY(-6px) scale(1.03);
}

.big {
    font-size: 28px;
    font-weight: bold;
}

.small {
    opacity: 0.7;
}

.animated-card {
    animation: slideUp 0.8s ease-out;
}

@keyframes slideUp {
    from {opacity:0; transform: translateY(30px);}
    to {opacity:1; transform: translateY(0);}
}

.user-bubble {
    background: linear-gradient(135deg,#2563eb,#1e40af);
    padding: 12px 16px;
    border-radius: 18px 18px 4px 18px;
    margin: 8px 0;
    max-width: 75%;
    margin-left: auto;
}

.bot-bubble {
    background: #1f2933;
    padding: 12px 16px;
    border-radius: 18px 18px 18px 4px;
    margin: 8px 0;
    max-width: 75%;
    margin-right: auto;
}
</style>
""", unsafe_allow_html=True)

# ==================================================
# HEADER
# ==================================================
st.markdown("## ✈️ Travel AI Agent")
st.caption("Plan your trip smartly with AI ✨")

# ==================================================
# CITY SELECTION
# ==================================================
cities = sorted(list(set(h["city"] for h in hotels)))

c1, c2 = st.columns(2)
with c1:
    from_city = st.selectbox("From City", cities)
with c2:
    to_city = st.selectbox("Destination City", cities)

# ==================================================
# FLIGHT ROUTES
# ==================================================
st.divider()
st.markdown("### ✈️ Flight Options")

route_data = find_routes(flights, from_city, to_city)

if route_data["type"] == "direct":
    st.success("✅ Direct flights available")
    selected_flight = st.selectbox(
        "Choose Flight",
        route_data["routes"],
        format_func=lambda r: f"{r[0]['airline']} | ₹{r[0]['price']}"
    )[0]
else:
    st.warning("⚠️ No direct flights. Showing connecting routes")

    labels = []
    for r in route_data["routes"]:
        labels.append(
            f"{r[0]['from']} → {r[0]['to']} → {r[1]['to']} | ₹{r[0]['price'] + r[1]['price']}"
        )

    idx = st.selectbox("Choose Route", range(len(labels)), format_func=lambda i: labels[i])

    selected_flight = {
        "airline": f"{route_data['routes'][idx][0]['airline']} + {route_data['routes'][idx][1]['airline']}",
        "price": route_data['routes'][idx][0]['price'] + route_data['routes'][idx][1]['price']
    }

# ==================================================
# PLACES
# ==================================================
selected_city = st.selectbox(
    "🌆 City to Explore",
    sorted(list(set(p["city"] for p in places)))
)

recommended_places = [p for p in places if p["city"] == selected_city]

# ==================================================
# HOTEL + DAYS
# ==================================================
st.divider()
filtered_hotels = [h for h in hotels if h["city"] == to_city]

c3, c4 = st.columns(2)
with c3:
    st.info(f"✈️ {selected_flight['airline']} | ₹{selected_flight['price']}")

with c4:
    selected_hotel = st.selectbox(
        "Choose Hotel",
        filtered_hotels,
        format_func=lambda h: f"{h['name']} | ₹{h['price_per_night']}/night"
    )

days = st.slider("📅 Trip Duration (days)", 1, 10, 3)

# ==================================================
# BUDGET
# ==================================================
if st.button("💰 Estimate Budget"):
    budget = estimate_budget(
        selected_flight["price"],
        selected_hotel["price_per_night"],
        days
    )

    st.session_state.budget = budget

    b1, b2, b3, b4 = st.columns(4)
    b1.markdown(f"<div class='card'><div class='big'>₹{budget['flight_cost']}</div><div class='small'>Flight</div></div>", unsafe_allow_html=True)
    b2.markdown(f"<div class='card'><div class='big'>₹{budget['hotel_cost']}</div><div class='small'>Hotel</div></div>", unsafe_allow_html=True)
    b3.markdown(f"<div class='card'><div class='big'>₹{budget['local_expenses']}</div><div class='small'>Local</div></div>", unsafe_allow_html=True)
    b4.markdown(f"<div class='card'><div class='big'>₹{budget['total_estimated_budget']}</div><div class='small'>Total</div></div>", unsafe_allow_html=True)

    st.session_state.story = f"""
🌄 **Your Adventure Begins!**

✈️ From **{from_city}** to **{to_city}** with **{selected_flight['airline']}**

🏨 Stay at **{selected_hotel['name']}**  
⏳ Duration: **{days} days**

💖 A beautiful journey awaits you!
"""

# ==================================================
# STORY CARD
# ==================================================
if st.session_state.story:
    st.markdown(
        f"<div class='card animated-card'>{st.session_state.story}</div>",
        unsafe_allow_html=True
    )

# ==================================================
# MAP
# ==================================================
st.divider()
if st.button("🗺️ Show Places on Map"):
    show_places_map(recommended_places)

# ==================================================
# CHATBOT
# ==================================================
st.divider()

user_msg = st.chat_input("Ask anything about your trip ✈️")

if user_msg:
    context = {
        "flight": selected_flight,
        "hotel": selected_hotel,
        "budget": st.session_state.budget["total_estimated_budget"] if "budget" in st.session_state else 0,
        "places": recommended_places
    }

    reply = travel_chatbot(user_msg, context)

    st.session_state.chat_history.append(("user", user_msg))
    st.session_state.chat_history.append(("bot", reply))

for sender, msg in st.session_state.chat_history:
    if sender == "user":
        st.markdown(f"<div class='user-bubble'>🧑 {msg}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot-bubble'>🤖 {msg}</div>", unsafe_allow_html=True)
 




