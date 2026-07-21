import json
from pprint import pprint

from graph import graph

question = input("Ask your travel query: ")

initial_state = {
    "question": question,
    "city": "",
    "days": 0,
    "budget": "",
    "next_tool": "",
    "completed_tools": [],
    "weather": "",
    "flights": "",
    "hotels": "",
    "restaurants": "",
    "attractions": "",
    "itinerary": "",
}

print("\nRunning graph...\n")

result = graph.invoke(initial_state)

print("\n========== FINAL STATE ==========\n")
pprint(result)

print("\n=================================\n")

itinerary = result.get("itinerary", "")

print("\n========== TRAVEL PLAN ==========\n")

if not itinerary:
    print("ERROR: Itinerary is empty!")
else:
    try:
        days = json.loads(itinerary)
        for day in days:
            print(f"Day {day.get('Day')}")
            for key, val in day.items():
                if key != "Day":
                    print(f"  {key}: {val}")
            print()
    except Exception:
        print(itinerary)