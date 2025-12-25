from pydantic import BaseModel
from typing import List, Optional


class HealthResponse(BaseModel):
    status: str


class StatsResponse(BaseModel):
    documents_ingested: int
    total_queries: int
    avg_latency_ms: float
