from fastapi import FastAPI
from .models.schemas import HealthResponse, StatsResponse
from .core.stats import get_stats
from .api.ingest import router as ingest_router
from .api.query import router as query_router
from .api.ingest_file import router as ingest_file_router
from .core.llm import check_ollama
from contextlib import asynccontextmanager
from dotenv import load_dotenv
load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    check_ollama()
    yield

app = FastAPI(title="LLM Document Intelligence API", lifespan=lifespan)
# app = FastAPI(title="LLM Document Intelligence API")
app.include_router(ingest_router)
app.include_router(query_router)
app.include_router(ingest_file_router)


@app.get("/")
def root():
    return {"status": "ok", "message": "API is running"}


@app.get("/health", response_model=HealthResponse)
def health_check():
    return HealthResponse(status="ok")


@app.get("/stats", response_model=StatsResponse)
def stats():
    stats_data = get_stats()
    return StatsResponse(**stats_data)
