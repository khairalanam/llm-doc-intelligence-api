from app.utils.chunking import chunk_text
from app.core.embeddings import create_embeddings
from app.core.vector_store import VectorStore, EMBEDDING_DIM
import numpy as np
import os
import tempfile


def test_chunk_text():
    text = "Hello world! This is a test."
    chunks = chunk_text(text)
    assert isinstance(chunks, list)
    assert len(chunks) >= 1


def test_create_embeddings():
    chunks = ["Hello world", "Test"]
    embeddings, _ = create_embeddings(chunks)
    assert isinstance(embeddings, np.ndarray)
    assert embeddings.shape[0] == len(chunks)


def test_vector_store_add_count():
    with tempfile.TemporaryDirectory() as tmpdir:
        faiss_path = os.path.join(tmpdir, "faiss.index")
        chunks_path = os.path.join(tmpdir, "chunks.pkl")

        store = VectorStore(faiss_path=faiss_path, chunks_path=chunks_path)
        arr = np.random.rand(2, EMBEDDING_DIM).astype("float32")
        chunks = ["chunk1", "chunk2"]

        initial_count = store.count()
        store.add(arr, chunks)

        assert store.count() == initial_count + 2
        indices = [initial_count, initial_count + 1]
        retrieved_chunks = store.get_chunks(indices)
        assert retrieved_chunks == chunks
