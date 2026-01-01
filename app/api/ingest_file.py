from fastapi import APIRouter, UploadFile, File
import time

from ..utils.file_loader import load_pdf, load_txt
from ..utils.chunking import chunk_text
from ..core.embeddings import create_embeddings
from ..core.vector_store import vector_store
from ..core.stats import update_stats

router = APIRouter()


@router.post("/ingest-file")
async def ingest_file(file: UploadFile = File(...)):
    start = time.time()

    file_bytes = await file.read()

    filename = file.filename

    if not filename:
        return {"error": "Filename missing"}

    filename = filename.lower()

    if filename.endswith(".pdf"):
        text = load_pdf(file_bytes)
    elif filename.endswith(".txt"):
        text = load_txt(file_bytes)
    else:
        return {"error": "Unsupported file type"}

    chunks = chunk_text(text)
    embeddings, embed_time = create_embeddings(chunks)
    vector_store.add(embeddings, chunks)

    update_stats(len(chunks), embed_time)

    return {
        "filename": file.filename,
        "chunks": len(chunks),
        "embedding_dim": embeddings.shape[1],
        "ingestion_time_ms": int((time.time() - start) * 1000),
        "status": "success"
    }
