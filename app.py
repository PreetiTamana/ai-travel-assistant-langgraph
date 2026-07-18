import json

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
    "itinerary": ""
}

result = graph.invoke(initial_state)

itinerary = result["itinerary"]

print("\n========== TRAVEL PLAN ==========\n")

try:
    days = json.loads(itinerary)
    for day in days:
        print(f"Day {day.get('Day')}")
        for key, val in day.items():
            if key != "Day":
                print(f"  {key}: {val}")
        print()
except (json.JSONDecodeError, TypeError):
    
    print(itinerary)