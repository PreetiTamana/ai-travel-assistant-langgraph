from typing import TypedDict


class State(TypedDict):
    question: str

    city: str
    days: int
    budget: str

    weather: str
    flights: str
    hotels: str
    attractions: str
    restaurants: str

    itinerary: str

    next_tool: str

    completed_tools: list[str]