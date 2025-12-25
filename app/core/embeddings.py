import time
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(texts: list[str]):
    start = time.time()
    embeddings = model.encode(texts)
    elapsed_ms = int((time.time() - start) * 1000)

    return np.array(embeddings), elapsed_ms
