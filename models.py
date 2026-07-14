from pydantic import BaseModel


class PlannerDecision(BaseModel):
    city: str
    days: int
    budget: str
    next_tool: str


class Itinerary(BaseModel):

    itinerary: str