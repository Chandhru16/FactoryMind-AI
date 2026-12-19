from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from app.orchestrator import FactoryOrchestrator
from app.schemas import ApprovalRequest, SensorReading, SimulationRequest
from app.services.database import initialize_database, list_events, update_approval
from app.services.simulator import generate_reading


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title="FactoryMind AI API",
    version="1.1.0",
    description="Multi-agent smart factory prototype API",
    lifespan=lifespan,
)
engine = FactoryOrchestrator()


@app.get("/")
def root():
    return {"service": "FactoryMind AI API", "docs": "/docs", "health": "/health"}


@app.get("/health")
def health():
    return {"status": "ok", "service": "FactoryMind AI API"}


@app.post("/simulate")
def simulate(request: SimulationRequest):
    reading = generate_reading(request.scenario, request.machine_id)
    return engine.process(reading)


@app.post("/analyze")
def analyze(reading: SensorReading):
    return engine.process(reading)


@app.get("/events")
def events(limit: int = 50):
    if not 1 <= limit <= 200:
        raise HTTPException(status_code=400, detail="limit must be between 1 and 200")
    return list_events(limit)


@app.post("/events/{event_id}/approval")
def approve(event_id: str, request: ApprovalRequest):
    result = update_approval(event_id, request.approved, request.reviewer)
    if result is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return result
