from pydantic import BaseModel


class PlannerDecision(BaseModel):
    city: str
    days: int = 3
    budget: str = "medium"
    next_tool: str = "weather"


class Itinerary(BaseModel):
    itinerary: str