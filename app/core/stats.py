total_documents = 0
total_chunks = 0
total_ingestion_time_ms = 0


def update_stats(chunks: int, ingestion_time_ms: int):
    global total_documents, total_chunks, total_ingestion_time_ms
    total_documents += 1
    total_chunks += chunks
    total_ingestion_time_ms += ingestion_time_ms


def get_stats():
    avg_time = (
        total_ingestion_time_ms / total_documents
        if total_documents > 0 else 0
    )
    return {
        "total_documents": total_documents,
        "total_chunks": total_chunks,
        "avg_ingestion_time_ms": round(avg_time, 2),
    }
