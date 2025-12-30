from fastapi import APIRouter
import time

from ..models.schemas import QueryRequest, QueryResponse
from ..core.embeddings import create_embeddings
from ..core.vector_store import vector_store

router = APIRouter()


@router.post("/query", response_model=QueryResponse)
def query_docs(request: QueryRequest):
    start = time.time()

    query_embedding, _ = create_embeddings([request.question])
    indices = vector_store.search(query_embedding, request.top_k)

    # Dummy context (we’ll improve later)
    context = "Relevant information retrieved from documents."

    answer = f"Answer based on context: {context}"

    latency_ms = int((time.time() - start) * 1000)

    return QueryResponse(
        answer=answer,
        context_chunks=len(indices),
        latency_ms=latency_ms
    )
