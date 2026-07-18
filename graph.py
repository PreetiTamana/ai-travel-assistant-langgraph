from langgraph.graph import StateGraph, END

from state import State

from nodes import (
    planner,
    weather_tool,
    flight_tool,
    hotel_tool,
    restaurant_tool,
    attraction_tool,
    itinerary_generator,
)

builder = StateGraph(State)

builder.add_node("planner", planner)
builder.add_node("weather", weather_tool)
builder.add_node("flights", flight_tool)
builder.add_node("hotels", hotel_tool)
builder.add_node("restaurants", restaurant_tool)
builder.add_node("attractions", attraction_tool)
builder.add_node("generate_itinerary", itinerary_generator)

builder.set_entry_point("planner")


def router(state):
    return state["next_tool"]


builder.add_conditional_edges(
    "planner",
    router,
    {
        "weather": "weather",
        "flights": "flights",
        "hotels": "hotels",
        "restaurants": "restaurants",
        "attractions": "attractions",
        "generate_itinerary": "generate_itinerary",
    },
)

builder.add_edge("weather", "planner")
builder.add_edge("flights", "planner")
builder.add_edge("hotels", "planner")
builder.add_edge("restaurants", "planner")
builder.add_edge("attractions", "planner")

builder.add_edge(
    "generate_itinerary",
    END,
)

graph = builder.compile()