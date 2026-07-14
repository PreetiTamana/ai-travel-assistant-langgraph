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

print(result["itinerary"])

print("\n========== TRAVEL PLAN ==========\n")

print(result["itinerary"])