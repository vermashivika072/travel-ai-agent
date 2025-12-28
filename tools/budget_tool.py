"""
Budget Estimation Tool

This tool calculates the total estimated budget for a trip
based on flight cost, hotel cost, and daily local expenses.
"""


def estimate_budget(flight_price, hotel_price_per_night, days, daily_expense=800):
    """
    Estimate total travel budget.

    Parameters:
    - flight_price: cost of flight
    - hotel_price_per_night: hotel cost per night
    - days: number of trip days
    - daily_expense: estimated daily food & local travel cost

    Returns:
    - budget breakdown as a dictionary
    """
    hotel_total = hotel_price_per_night * (days - 1)
    local_expense_total = daily_expense * days

    total_cost = flight_price + hotel_total + local_expense_total

    return {
        "flight_cost": flight_price,
        "hotel_cost": hotel_total,
        "local_expenses": local_expense_total,
        "total_estimated_budget": total_cost
    }
