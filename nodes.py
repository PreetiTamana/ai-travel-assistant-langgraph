import json
import re

from langchain_ollama import ChatOllama

from prompts import PLANNER_PROMPT, ITINERARY_PROMPT

from models import PlannerDecision

from tools.weather import get_weather
from tools.flights import get_flights
from tools.hotels import get_hotels
from tools.restaurants import get_restaurants
from tools.attractions import get_attractions


planner_llm = ChatOllama(
    model="qwen3:4b",
    temperature=0.2,
    num_predict=300,
)

itinerary_llm = ChatOllama(
    model="qwen3:4b",
    temperature=0.6,
    num_predict=300,
)


# -------------------------
# Helper
# -------------------------

def extract_json(text: str):
    """
    Extract first JSON object from LLM response.
    Handles markdown code blocks too.
    """
    text = text.strip()

    if text.startswith("```"):
        text = re.sub(r"```json|```", "", text).strip()

    start = text.find("{")
    end = text.rfind("}")

    if start == -1 or end == -1:
        raise ValueError(f"No JSON found:\n{text}")

    return json.loads(text[start:end + 1])


# -------------------------
# Planner
# -------------------------

def planner(state):

    print("\nPlanner Running")
    print("Completed:", state["completed_tools"])

    if state["city"] == "":

        prompt = PLANNER_PROMPT.format(
            question=state["question"],
            completed_tools=state["completed_tools"]
        )

        response = planner_llm.invoke(prompt)

        print("\n========== RAW PLANNER ==========\n")
        print(repr(response.content))
        print("\n===============================\n")

        data = extract_json(response.content)

        state["city"] = data.get("city", "")
        state["days"] = data.get("days", 3)
        state["budget"] = data.get("budget", "medium")

    completed = state["completed_tools"]

    if "weather" not in completed:
        state["next_tool"] = "weather"

    elif "flights" not in completed:
        state["next_tool"] = "flights"

    elif "hotels" not in completed:
        state["next_tool"] = "hotels"

    elif "restaurants" not in completed:
        state["next_tool"] = "restaurants"

    elif "attractions" not in completed:
        state["next_tool"] = "attractions"

    else:
        state["next_tool"] = "generate_itinerary"

    print("Routing ->", state["next_tool"])

    return state


# -------------------------
# Weather
# -------------------------

def weather_tool(state):

    print("Weather Tool Running")

    state["weather"] = get_weather(state["city"])

    state["completed_tools"].append("weather")

    return state


# -------------------------
# Flights
# -------------------------

def flight_tool(state):

    print("Flight Tool Running")

    state["flights"] = get_flights(state["city"])

    state["completed_tools"].append("flights")

    return state


# -------------------------
# Hotels
# -------------------------

def hotel_tool(state):

    print("Hotel Tool Running")

    state["hotels"] = get_hotels(state["city"])

    state["completed_tools"].append("hotels")

    return state


# -------------------------
# Restaurants
# -------------------------

def restaurant_tool(state):

    print("Restaurant Tool Running")

    state["restaurants"] = get_restaurants(state["city"])

    state["completed_tools"].append("restaurants")

    return state


# -------------------------
# Attractions
# -------------------------

def attraction_tool(state):

    print("Attraction Tool Running")

    state["attractions"] = get_attractions(state["city"])

    state["completed_tools"].append("attractions")

    return state


# -------------------------
# Itinerary
# -------------------------

def itinerary_generator(state):

    print("\nItinerary Generator Running\n")

    prompt = ITINERARY_PROMPT.format(
        city=state["city"],
        days=state["days"],
        budget=state["budget"],
        weather=state["weather"],
        flights=state["flights"],
        hotels=state["hotels"],
        restaurants=state["restaurants"],
        attractions=state["attractions"],
    )

    response = itinerary_llm.invoke(prompt)

    print("\n========== RAW ITINERARY ==========\n")
    print(response.content[:500])
    print("\n===================================\n")

    state["itinerary"] = response.content

    return state