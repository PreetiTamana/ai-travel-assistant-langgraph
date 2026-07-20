# AI Travel Assistant

An AI-powered Travel Assistant built using **LangGraph**, **Ollama**, and **Python** that plans personalized trips by orchestrating multiple travel tools through an agentic workflow.

## Features

- AI Planner Agent
- Weather Information
- Flight Recommendations
- Hotel Suggestions
- Restaurant Recommendations
- Tourist Attraction Suggestions
- AI-generated Day-wise Travel Itinerary
- Multi-step workflow using LangGraph
- State Management using TypedDict
- Conditional Tool Routing

---

## Architecture

```
User Query
      │
      ▼
 Planner Agent
      │
      ▼
 ┌───────────────┐
 │ Weather Tool  │
 └───────────────┘
      │
      ▼
 Flight Tool
      │
      ▼
 Hotel Tool
      │
      ▼
 Restaurant Tool
      │
      ▼
 Attraction Tool
      │
      ▼
 Itinerary Generator
      │
      ▼
 Final Travel Plan
```

---

## Tech Stack

- Python
- LangGraph
- Ollama
- LangChain
- Pydantic
- TypedDict

---

## Project Structure

```
travel-assistant/
│
├── app.py
├── graph.py
├── nodes.py
├── state.py
├── models.py
├── prompts.py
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

## Workflow

1. User enters a travel query.
2. Planner Agent extracts:
   - Destination
   - Trip Duration
   - Budget
3. LangGraph routes the workflow.
4. Travel tools are executed one by one.
5. All collected information is stored in a shared state.
6. The Itinerary Agent generates a complete travel plan.

---

## Example

### Input

```
Plan a 3-day trip to Goa
```

### Output

```
Goa Travel Itinerary

Overview
...

Day 1
Morning
Afternoon
Evening

Day 2
...

Day 3
...

Estimated Budget
...

Final Note
...
```

---

## Concepts Used

- Agentic AI
- Multi-Agent Workflow
- State Management
- Conditional Edges
- Prompt Engineering
- LLM Integration
- Tool Calling
- Workflow Orchestration

---

## Future Improvements

- Real-time Weather API Integration
- Flight Search API Integration
- Hotel Booking API Integration
- Google Maps Integration
- PDF Itinerary Export
- Streamlit Frontend
- Memory Support
- Retrieval-Augmented Generation (RAG)
- Voice-based Travel Assistant

---

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/travel-assistant.git
```

Navigate to the project

```bash
cd travel-assistant
```

Install dependencies

```bash
pip install -r requirements.txt
```

Start the Ollama server

```bash
ollama serve
```

Pull the required model

```bash
ollama pull qwen3:4b
```

Run the application

```bash
python app.py
```

---

## Learning Outcomes

This project demonstrates:

- Building AI agents using LangGraph
- Workflow orchestration with conditional routing
- State management across multiple agents
- Prompt engineering
- Integration of local LLMs using Ollama
- Multi-step reasoning and tool execution

---

## License

This project is intended for learning and educational purposes.