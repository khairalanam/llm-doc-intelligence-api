from functools import lru_cache
import numpy as np
from typing import Tuple


@lru_cache(maxsize=128)
def cached_query_embedding(query: str) -> Tuple[float, ...]:
    from app.core.embeddings import create_embeddings

    emb, _ = create_embeddings([query])
    return tuple(emb[0])


@lru_cache(maxsize=128)
def cached_answer(context: str, question: str) -> str:
    from app.core.llm import generate_answer
    return generate_answer(context, question)
