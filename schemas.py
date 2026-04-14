from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum

class BudgetLevel(str, Enum):
    budget = "budget"
    mid    = "mid"
    luxury = "luxury"

class ItineraryRequest(BaseModel):
    destination: str          = Field(..., example="Tokyo, Japan")
    days: int                 = Field(..., ge=1, le=30, example=5)
    interests: List[str]      = Field(..., example=["food", "temples", "hiking"])
    budget: BudgetLevel       = Field(BudgetLevel.mid, example="mid")
    travelers: int            = Field(1, ge=1, le=20)
    starting_location: Optional[str] = Field(None, example="Shinjuku")

class Activity(BaseModel):
    time: str           # e.g. "9:00 AM"
    title: str
    description: str
    duration_hours: float
    cost_estimate: Optional[str]
    tips: Optional[str]

class DayPlan(BaseModel):
    day: int
    theme: str
    activities: List[Activity]
    meals: List[str]
    accommodation_suggestion: Optional[str]

class ItineraryResponse(BaseModel):
    destination: str
    total_days: int
    budget_level: str
    summary: str
    days: List[DayPlan]
    general_tips: List[str]
    estimated_total_cost: Optional[str]