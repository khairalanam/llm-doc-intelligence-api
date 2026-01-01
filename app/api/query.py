from fastapi import APIRouter
import time

from urllib3 import request

from ..models.schemas import QueryRequest, QueryResponse
from ..core.embeddings import create_embeddings
from ..core.vector_store import vector_store
from ..core.llm import generate_answer

router = APIRouter()


@router.post("/query", response_model=QueryResponse)
def query_docs(request: QueryRequest):
    start = time.time()

    query_embedding, _ = create_embeddings([request.question])
    indices = vector_store.search(query_embedding, request.top_k)

    context = "Relevant information retrieved from documents."
    answer = generate_answer(context, request.question)

    latency_ms = int((time.time() - start) * 1000)

    return QueryResponse(
        answer=answer,
        context_chunks=len(indices),
        latency_ms=latency_ms
    )
