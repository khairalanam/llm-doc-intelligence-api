import faiss
import os
import numpy as np
import pickle


ROOT_DIR = os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))
DATA_PATH = os.path.join(ROOT_DIR, "data", "faiss.index")
CHUNKS_PATH = os.path.join(ROOT_DIR, "data", "chunks.pkl")

EMBEDDING_DIM = 384


class VectorStore:
    def __init__(self):
        if os.path.exists(DATA_PATH) and os.path.getsize(DATA_PATH) > 0:
            self.index = faiss.read_index(DATA_PATH)
        else:
            self.index = faiss.IndexFlatL2(EMBEDDING_DIM)
            faiss.write_index(self.index, DATA_PATH)

        if os.path.exists(CHUNKS_PATH):
            with open(CHUNKS_PATH, "rb") as f:
                self.chunks = pickle.load(f)
        else:
            self.chunks = []

    def add(self, vectors: np.ndarray, chunks: list[str]):
        vectors = np.array(vectors, dtype=np.float32)
        if len(vectors.shape) != 2 or vectors.shape[1] != EMBEDDING_DIM:
            raise ValueError(
                f"Vectors must be 2D with shape (n, {EMBEDDING_DIM}), got {vectors.shape}"
            )

        self.index.add(vectors)
        self.chunks.extend(chunks)

        faiss.write_index(self.index, DATA_PATH)
        with open(CHUNKS_PATH, "wb") as f:
            pickle.dump(self.chunks, f)

    def count(self):
        return self.index.ntotal

    def search(self, query_vector: np.ndarray, top_k: int):
        distances, indices = self.index.search(query_vector, top_k)
        return indices[0]

    def get_chunks(self, indices):
        return [self.chunks[i] for i in indices]


vector_store = VectorStore()
