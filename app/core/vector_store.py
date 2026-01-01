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
    def __init__(self, faiss_path=DATA_PATH, chunks_path=CHUNKS_PATH):
        self.faiss_path = faiss_path
        self.chunks_path = chunks_path
        if os.path.exists(self.faiss_path) and os.path.getsize(self.faiss_path) > 0:
            self.index = faiss.read_index(self.faiss_path)
        else:
            self.index = faiss.IndexFlatL2(EMBEDDING_DIM)
            faiss.write_index(self.index, self.faiss_path)

        if os.path.exists(self.chunks_path) and os.path.getsize(self.chunks_path) > 0:
            with open(self.chunks_path, "rb") as f:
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

        faiss.write_index(self.index, self.faiss_path)
        with open(self.chunks_path, "wb") as f:
            pickle.dump(self.chunks, f)

    def count(self):
        return self.index.ntotal

    def search(self, query_vector: np.ndarray, top_k: int):
        distances, indices = self.index.search(query_vector, top_k)
        return indices[0]

    def get_chunks(self, indices):
        valid_chunks = [self.chunks[i]
                        for i in indices if 0 <= i < len(self.chunks)]
        if len(valid_chunks) < len(indices):
            print("Warning: some requested indices were invalid and skipped.")
        return valid_chunks


vector_store = VectorStore()
