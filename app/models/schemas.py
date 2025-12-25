from pydantic import BaseModel
from typing import List, Optional


class HealthResponse(BaseModel):
    status: str


class StatsResponse(BaseModel):
    documents_ingested: int
    total_queries: int
    avg_latency_ms: float


class IngestRequest(BaseModel):
    document_id: str
    text: str


class IngestResponse(BaseModel):
    document_id: str
    num_chunks: int
    embedding_dim: int
    ingestion_time_ms: int
    status: str
