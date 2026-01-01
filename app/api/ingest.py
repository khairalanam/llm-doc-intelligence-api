from ..core.stats import update_stats
from ..core.vector_store import vector_store
from ..core.embeddings import create_embeddings
from ..utils.chunking import chunk_text
from ..models.schemas import IngestRequest, IngestResponse
from fastapi import APIRouter
import os
import sys
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.append(ROOT_DIR)


router = APIRouter()


@router.post("/ingest", response_model=IngestResponse)
def ingest_document(request: IngestRequest):
    chunks = chunk_text(request.text)

    embeddings, embedding_time = create_embeddings(chunks)
    vector_store.add(embeddings, chunks)

    update_stats(len(chunks), embedding_time)

    return IngestResponse(
        document_id=request.document_id,
        num_chunks=len(chunks),
        embedding_dim=embeddings.shape[1],
        ingestion_time_ms=embedding_time,
        status="success"
    )
