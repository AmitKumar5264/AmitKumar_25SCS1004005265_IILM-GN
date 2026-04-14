import os
import json
from dotenv import load_dotenv
from anthropic import Anthropic
from schemas import ItineraryRequest, ItineraryResponse
load_dotenv()
client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

SYSTEM_PROMPT = """You are an expert travel planner. 
Generate detailed, practical travel itineraries.
Always respond with valid JSON only — no markdown fences, no extra text.
The JSON must match the schema provided exactly."""

def build_prompt(req: ItineraryRequest) -> str:
    return f"""Create a {req.days}-day itinerary for {req.destination}.

Traveler profile:
- Interests: {", ".join(req.interests)}
- Budget: {req.budget.value}
- Group size: {req.travelers} traveler(s)
- Starting area: {req.starting_location or "city center"}

Return a JSON object with this exact structure:
{{
  "destination": string,
  "total_days": number,
  "budget_level": string,
  "summary": string (2-3 sentences),
  "days": [
    {{
      "day": number,
      "theme": string,
      "activities": [
        {{
          "time": string,
          "title": string,
          "description": string,
          "duration_hours": number,
          "cost_estimate": string or null,
          "tips": string or null
        }}
      ],
      "meals": [string],
      "accommodation_suggestion": string or null
    }}
  ],
  "general_tips": [string],
  "estimated_total_cost": string or null
}}"""

def generate_itinerary(req: ItineraryRequest) -> ItineraryResponse:
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": build_prompt(req)}]
    )

    raw = response.content[0].text.strip()

    # Strip accidental markdown fences if present
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]

    data = json.loads(raw)
    return ItineraryResponse(**data)