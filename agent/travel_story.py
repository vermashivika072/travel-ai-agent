def generate_travel_story(flight, hotel, places):
    story = f"""
🌍 **Your AI-Generated Travel Story**

You begin your journey with an exciting flight from **{flight['from']}** to **{flight['to']}**.
As the plane takes off, excitement fills the air.

After landing, you check into the beautiful **{hotel['name']}** hotel,
where comfort and relaxation await you.

During your trip, you explore amazing places like:
"""

    for place in places:
        story += f"- 🌟 {place['name']}\n"

    story += """
Each destination leaves you with unforgettable memories,
beautiful photos, and stories to tell forever.

✨ **This trip was planned by your AI Travel Assistant.**
"""

    return story
