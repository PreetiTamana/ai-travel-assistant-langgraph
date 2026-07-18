from langchain_ollama import ChatOllama

from prompts import PLANNER_PROMPT
from prompts import ITINERARY_PROMPT
from models import PlannerDecision

llm = ChatOllama(
    model="qwen3:4b",
    num_predict=2000,   
)

planner_llm = llm.with_structured_output(
    PlannerDecision
)

def planner(state):
    completed = state["completed_tools"]

    if not state.get("city"):
        prompt = PLANNER_PROMPT.format(
            question=state["question"],
            completed_tools=completed,
        )
        response = planner_llm.invoke(prompt)
        state["city"] = response.city
        state["days"] = response.days
        state["budget"] = response.budget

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

    return state

from tools.weather import get_weather

def weather_tool(state):

    city = state["city"]

    weather = get_weather(city)

    state["weather"] = weather

    state["completed_tools"].append("weather")

    return state

from tools.flights import get_flights

def flight_tool(state):

    city = state["city"]

    flight = get_flights(city)

    state["flights"] = flight

    state["completed_tools"].append(
        "flights"
    )

    return state

from tools.hotels import get_hotels

def hotel_tool(state):

    city = state["city"]

    hotel = get_hotels(city)

    state["hotels"] = hotel

    state["completed_tools"].append("hotels")

    return state

from tools.restaurants import get_restaurants
def restaurant_tool(state):

    city = state["city"]

    restaurant = get_restaurants(city)

    state["restaurants"] = restaurant

    state["completed_tools"].append("restaurants")

    return state

from tools.attractions import get_attractions

def attraction_tool(state):

    city = state["city"]

    attraction = get_attractions(city)

    state["attractions"] = attraction

    state["completed_tools"].append("attractions")

    return state

from models import Itinerary

itinerary_llm = llm.with_structured_output(
    Itinerary
)
def itinerary_generator(state):

    prompt = ITINERARY_PROMPT.format(

        city=state["city"],

        days=state["days"],

        budget=state["budget"],

        weather=state["weather"],

        flights=state["flights"],

        hotels=state["hotels"],

        restaurants=state["restaurants"],

        attractions=state["attractions"]

    )

    response = itinerary_llm.invoke(prompt)

    state["itinerary"] = response.itinerary

    return state


