total_documents = 0
total_chunks = 0
total_ingestion_time_ms = 0

total_queries = 0
total_query_latency_ms = 0
total_context_hits = 0


def update_query_stats(latency_ms: int, context_hit: bool):
    global total_queries, total_query_latency_ms, total_context_hits

    total_queries += 1
    total_query_latency_ms += latency_ms

    if context_hit:
        total_context_hits += 1


def update_stats(chunks: int, ingestion_time_ms: int):
    global total_documents, total_chunks, total_ingestion_time_ms
    total_documents += 1
    total_chunks += chunks
    total_ingestion_time_ms += ingestion_time_ms


def get_stats():
    avg_ingestion = (
        total_ingestion_time_ms / total_documents
        if total_documents > 0 else 0
    )

    avg_query_latency = (
        total_query_latency_ms / total_queries
        if total_queries > 0 else 0
    )

    context_hit_rate = (
        total_context_hits / total_queries
        if total_queries > 0 else 0
    )

    return {
        "total_documents": total_documents,
        "total_chunks": total_chunks,
        "avg_ingestion_time_ms": round(avg_ingestion, 2),
        "total_queries": total_queries,
        "avg_query_latency_ms": round(avg_query_latency, 2),
        "context_hit_rate": round(context_hit_rate, 2),
    }
