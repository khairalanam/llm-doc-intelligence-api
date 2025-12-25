from fastapi import FastAPI
import uvicorn

from models.schemas import HealthResponse, StatsResponse
from core.stats import get_stats

app = FastAPI(title="LLM Document Intelligence API")


@app.get("/")
def root():
    return {"status": "ok", "message": "API is running"}


@app.get("/health", response_model=HealthResponse)
def health_check():
    return HealthResponse(status="healthy")


@app.get("/stats", response_model=StatsResponse)
def stats():
    stats_data = get_stats()
    return StatsResponse(**stats_data)


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
