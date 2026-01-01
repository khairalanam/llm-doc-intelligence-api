from pydantic import BaseModel
from typing import List, Optional


class HealthResponse(BaseModel):
    status: str


class StatsResponse(BaseModel):
    total_documents: int
    total_chunks: int
    avg_ingestion_time_ms: float
    total_queries: int
    avg_query_latency_ms: float
    context_hit_rate: float


class IngestRequest(BaseModel):
    document_id: str
    text: str


class IngestResponse(BaseModel):
    document_id: str
    num_chunks: int
    embedding_dim: int
    ingestion_time_ms: int
    status: str


class QueryRequest(BaseModel):
    question: str
    top_k: int = 3


class QueryResponse(BaseModel):
    answer: str
    context_chunks: int
    latency_ms: float
    context_hit: bool
