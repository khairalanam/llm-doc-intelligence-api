def context_hit(query: str, chunks: list[str]) -> bool:
    query_terms = set(query.lower().split())
    for chunk in chunks:
        chunk_terms = set(chunk.lower().split())
        if len(query_terms & chunk_terms) >= 1:
            return True
    return False
