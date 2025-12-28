def travel_chatbot(user_message, context):
    msg = user_message.lower()

    if "flight" in msg:
        return f"✈️ You can travel using {context['flight']['airline']} costing ₹{context['flight']['price']}."

    if "hotel" in msg:
        return f"🏨 I recommend {context['hotel']['name']} at ₹{context['hotel']['price_per_night']} per night."

    if "budget" in msg:
        return f"💰 Your estimated budget is ₹{context['budget']}."

    if "places" in msg or "visit" in msg:
        places = ", ".join([p["name"] for p in context["places"][:3]])
        return f"📍 You should visit: {places}"

    if "hello" in msg or "hi" in msg:
        return "👋 Hello! I am your Travel AI Assistant. Ask me anything about your trip."

    return "🤖 I can help you with flights, hotels, budget and places. Try asking!"
