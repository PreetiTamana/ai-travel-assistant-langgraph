# AI Travel Assistant 

An AI-powered multi-agent travel planner built with **LangGraph**, **LangChain**, and **Ollama**.

The assistant automatically gathers travel information using multiple tools and generates a complete travel itinerary.

---

## Features

- Multi-agent workflow using LangGraph
- AI planner extracts travel details from user queries
- Sequential tool execution
- Weather lookup
- Flight suggestions
- Hotel recommendations
- Restaurant recommendations
- Tourist attraction recommendations
- AI-generated itinerary
- Structured state management

---

## Workflow

User Query
↓
Planner
↓
Weather
↓
Flights
↓
Hotels
↓
Restaurants
↓
Attractions
↓
Itinerary Generator

---

## Tech Stack

- Python
- LangGraph
- LangChain
- Ollama
- Qwen 3 4B
- Pydantic

---

## Project Structure

```
travel-assistant/
│
├── app.py
├── graph.py
├── nodes.py
├── state.py
├── prompts.py
├── models.py
│
├── tools/
│   ├── weather.py
│   ├── flights.py
│   ├── hotels.py
│   ├── restaurants.py
│   └── attractions.py
│
└── README.md
```

---

## Example

**Input**

```
Plan a 3 day trip to Goa
```

**Output**

- Weather information
- Flight details
- Hotel recommendation
- Restaurant suggestions
- Attractions
- Complete day-wise itinerary

---

## Current Status

- Planner Agent ✅
- Weather Tool ✅
- Flight Tool ✅
- Hotel Tool ✅
- Restaurant Tool ✅
- Attraction Tool ✅
- Itinerary Generator ✅
- LangGraph Workflow ✅

---

## Improvements Planned

- Real weather API
- Real hotel API
- Flight API integration
- Google Maps integration
- Cost estimation
- PDF itinerary export
- Streamlit interface
- Memory support
- Parallel tool execution
- Faster inference using optimized models

---

## Notes

The current version uses mock travel tools for demonstration purposes. The planner normalizes city names before tool execution to ensure consistent lookups (e.g., `goa` → `Goa`).

Some responses may be slower because the project runs locally using Ollama. Performance optimization and parallel execution are planned in future updates.