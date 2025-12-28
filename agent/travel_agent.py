"""
Travel Planning Agent

This agent uses LangChain to orchestrate multiple tools
(flights, hotels, places, weather, budget) and generate
a complete travel itinerary.
"""

from langchain.agents import Tool, initialize_agent
from langchain.agents.agent_types import AgentType
from langchain.llms import OpenAI

# Import project tools
from tools.flight_tool import select_cheapest_flight
from tools.hotel_tool import select_best_hotel
from tools.places_tool import recommend_places
from tools.weather_tool import get_city_weather
from tools.budget_tool import estimate_budget


def create_travel_agent(openai_api_key):
    """
    Create and return a LangChain travel planning agent.
    """

    # Initialize LLM
    llm = OpenAI(
        temperature=0.2,
        openai_api_key=openai_api_key
    )

    # Define tools
    tools = [

        Tool(
            name="Flight Search Tool",
            func=lambda x: select_cheapest_flight(
                x["source"], x["destination"]
            ),
            description="Finds the cheapest flight between two cities"
        ),

        Tool(
            name="Hotel Recommendation Tool",
            func=lambda x: select_best_hotel(
                x["city"], x.get("budget"), x.get("min_rating", 3)
            ),
            description="Recommends best hotel based on budget and rating"
        ),

        Tool(
            name="Places Discovery Tool",
            func=lambda x: recommend_places(
                x["city"], x.get("days", 3)
            ),
            description="Suggests tourist places for itinerary planning"
        ),

        Tool(
            name="Weather Tool",
            func=lambda x: get_city_weather(
                x["latitude"], x["longitude"], x.get("days", 3)
            ),
            description="Provides day-wise weather forecast"
        ),

        Tool(
            name="Budget Estimation Tool",
            func=lambda x: estimate_budget(
                x["flight_price"],
                x["hotel_price"],
                x["days"]
            ),
            description="Calculates total estimated trip budget"
        )
    ]

    # Initialize agent
    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )

    return agent

