from fastapi import APIRouter
import time

from urllib3 import request

from ..models.schemas import QueryRequest, QueryResponse
from ..core.embeddings import create_embeddings
from ..core.vector_store import vector_store
from ..core.llm import generate_answer
from ..core.evaluation import context_hit
from ..core.stats import update_query_stats


router = APIRouter()


@router.post("/query", response_model=QueryResponse)
def query_docs(request: QueryRequest):
    start = time.perf_counter()

    # --- Retrieval ---
    query_embedding, _ = create_embeddings([request.question])
    indices = vector_store.search(query_embedding, request.top_k)
    chunks = vector_store.get_chunks(indices)

    # --- Context hit ---
    hit = context_hit(request.question, chunks)

    # --- LLM ---
    context = "\n".join(chunks)
    answer = generate_answer(context, request.question)

    latency_ms = int((time.perf_counter() - start) * 1000)

    update_query_stats(latency_ms, hit)

    return QueryResponse(
        answer=answer,
        context_chunks=len(chunks),
        latency_ms=latency_ms,
        context_hit=hit
    )
