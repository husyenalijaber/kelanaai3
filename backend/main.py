from fastapi import FastAPI
from pydantic import BaseModel
from services.trip_service import calculate_daily_budget, get_trip_category

app = FastAPI(title="KelanaAI", description="Smart Travel Planner API", version="0.3.0")


# ── Schema ────────────────────────────────────────────────────────────────────
class TripRequest(BaseModel):
    destination: str
    days: int
    budget: float


# ── Endpoints ─────────────────────────────────────────────────────────────────
@app.get("/")
def root():
    return {"message": "Welcome to KelanaAI"}


@app.get("/health")
def health():
    return {"status": "OK"}


@app.get("/api/v1/recommendations")
def get_recommendations():
    return ["Tokyo Tower", "Mount Fuji", "Shibuya"]


@app.get("/api/v1/transportations")
def get_transportations():
    return ["Bus", "Train", "Flight"]


@app.post("/api/v1/trips")
def create_trip(trip: TripRequest):
    daily_budget = calculate_daily_budget(trip.budget, trip.days)
    category     = get_trip_category(trip.budget)

    return {
        "destination":   trip.destination,
        "days":          trip.days,
        "budget":        trip.budget,
        "daily_budget":  daily_budget,
        "category":      category,
    }
