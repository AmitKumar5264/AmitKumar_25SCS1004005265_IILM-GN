from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import logging

from schemas import ItineraryRequest, ItineraryResponse
from generator import generate_itinerary

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Itinerary Generation API",
    description="AI-powered travel itinerary generator using Claude",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # restrict in production
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post(
    "/api/v1/itinerary",
    response_model=ItineraryResponse,
    summary="Generate a travel itinerary",
    tags=["itinerary"]
)
async def create_itinerary(request: ItineraryRequest):
    """
    Generate a personalized multi-day travel itinerary.

    - **destination**: City and country (e.g. "Paris, France")
    - **days**: Number of travel days (1–30)
    - **interests**: List of interest tags (food, museums, nightlife, etc.)
    - **budget**: budget | mid | luxury
    - **travelers**: Number of people
    - **starting_location**: Optional hotel area / neighborhood
    """
    logger.info(f"Generating itinerary: {request.destination}, {request.days}d")
    try:
        itinerary = generate_itinerary(request)
        return itinerary
    except ValueError as e:
        raise HTTPException(status_code=422, detail=f"Invalid AI response: {e}")
    except Exception as e:
        logger.error(f"Generation failed: {e}")
        raise HTTPException(status_code=500, detail="Itinerary generation failed")