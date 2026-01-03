from fastapi import APIRouter
import time

from ..models.schemas import QueryRequest, QueryResponse
from ..core.embeddings import create_embeddings
from ..core.vector_store import vector_store
from ..core.llm import generate_answer
from ..core.evaluation import context_hit
from ..core.stats import update_query_stats
from ..core.cache import cached_query_embedding, cached_answer
import numpy as np

MAX_CONTEXT_CHARS = 1500  # Max characters from context to send to LLM

"""
Dummy ingest request body for testing:
{
  "document_id": "doc_1",
  "text": "Artificial Intelligence (AI) is a transformative field of computer science focused on creating machines that mimic human intelligence, enabling them to learn, reason, solve problems, and perceive their environment to perform tasks, from powering virtual assistants and recommendation engines to driving complex medical diagnoses and autonomous vehicles, fundamentally reshaping industries by automating processes and offering new insights from vast data, while simultaneously presenting significant ethical questions about privacy, job displacement, and responsible development as it evolves."
}

Dummy query request body for testing:
{
  "question": "What does AI do?",
  "top_k": 3
}
"""


router = APIRouter()


@router.post("/query", response_model=QueryResponse)
def query_docs(request: QueryRequest):
    start = time.perf_counter()

    # --- Retrieval ---
    query_vec = np.array(
        cached_query_embedding(request.question),
        dtype=np.float32
    ).reshape(1, -1)
    indices = vector_store.search(query_vec, request.top_k)
    chunks = vector_store.get_chunks(indices)

    # --- Context hit ---
    hit = context_hit(request.question, chunks)

    # --- LLM ---

    context = "\n\n".join(chunks)
    context = context[:MAX_CONTEXT_CHARS]

    answer = cached_answer(context, request.question)

    latency_ms = int((time.perf_counter() - start) * 1000)

    update_query_stats(latency_ms, hit)

    return QueryResponse(
        answer=answer,
        context_chunks=len(chunks),
        latency_ms=latency_ms,
        context_hit=hit
    )
