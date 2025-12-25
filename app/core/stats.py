import time

_documents_ingested = 0
_total_queries = 0
_total_latency = 0.0


def record_ingest():
    global _documents_ingested
    _documents_ingested += 1


def record_query(latency_ms: float):
    global _total_queries, _total_latency
    _total_queries += 1
    _total_latency += latency_ms


def get_stats():
    avg_latency = (_total_latency /
                   _total_queries) if _total_queries > 0 else 0.0
    return {
        "documents_ingested": _documents_ingested,
        "total_queries": _total_queries,
        "avg_latency_ms": round(avg_latency, 2)
    }
