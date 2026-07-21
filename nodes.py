import json
import re

from ollama import chat

from prompts import PLANNER_PROMPT, ITINERARY_PROMPT

from tools.weather import get_weather
from tools.flights import get_flights
from tools.hotels import get_hotels
from tools.restaurants import get_restaurants
from tools.attractions import get_attractions


# -------------------------
# Helper
# -------------------------

from ollama import chat

def ask_llm(prompt):
    response = chat(
        model="qwen3:4b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("\nFULL RESPONSE\n")
    print(response)
    print("\n-------------------\n")

    return response["message"]["content"]


def extract_json(text: str):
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

    if not state["city"]:

        prompt = PLANNER_PROMPT.format(
            question=state["question"],
            completed_tools=state["completed_tools"],
        )

        print("\n========== PROMPT ==========\n")
        print(prompt)
        print("\n============================\n")

        content = ask_llm(prompt)

        print("\n========== RAW PLANNER ==========\n")
        print(repr(content))
        print("\n=================================\n")

        data = extract_json(content)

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

    itinerary = ask_llm(prompt)

    print("\n========== RAW ITINERARY ==========\n")
    print(itinerary[:1000])
    print("\n===================================\n")

    state["itinerary"] = itinerary

    return state