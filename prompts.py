PLANNER_PROMPT = """
Extract the travel information from the user's request.

Return ONLY valid JSON.

Schema:

{{
  "city": "<destination city>",
  "days": <integer>,
  "budget": "<low|medium|high>",
  "next_tool": "weather"
}}

Rules:
- If days are missing, use 3.
- If budget is missing, use "medium".
- next_tool is always "weather".
- Do not write explanations.
- Do not use markdown.
- Return JSON only.

User request:
{question}
"""

ITINERARY_PROMPT = """
You are an expert travel planner.

Create a complete {days}-day travel itinerary using ONLY the information below.

Trip Details
------------
City: {city}
Duration: {days} days
Budget: {budget}

Weather:
{weather}

Flights:
{flights}

Hotels:
{hotels}

Restaurants:
{restaurants}

Attractions:
{attractions}

Rules
-----
- Use only the provided hotels, restaurants, attractions, and flight information.
- Do not invent new places.
- Mention flight details on Day 1.
- Mention hotel check-in on Day 1.
- Mention hotel check-out or departure reminder on the last day.
- Include practical travel tips.
- Keep activities realistic and grouped by location.
- Stay within the specified budget.
- Return only the itinerary in Markdown.

Format
------

# 🌴 {city} Travel Itinerary

## Overview
Write a short 2–3 sentence introduction covering:
- Weather
- Travel style
- Budget

For each day include:

## Day X: <Theme>

Morning
- ...

Afternoon
- ...

Evening
- ...

🍽 Restaurant
...

🏨 Hotel (Day 1 only)
...

💡 Tip
...

After the final day include:

## Estimated Budget

- Accommodation
- Food
- Transport
- Activities
- Total Estimated Cost

## Final Note

Write a short friendly closing paragraph.

Generate all {days} days before stopping.
"""