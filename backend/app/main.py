from fastapi import FastAPI

app = FastAPI(
    title="TripPilot AI",
    description="Agentic AI Travel Planner",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {
        "status": "healthy",
        "service": "TripPilot AI",
        "version": "0.1.0"
    }


@app.get("/health")
async def health():
    return {"status": "ok"}
