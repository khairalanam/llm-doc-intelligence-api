import requests

OLLAMA_URL = "http://localhost:11434/api/generate"


def generate_answer(context: str, question: str) -> str:
    prompt = f"""
Answer the question using only the context below.

Context:
{context}

Question:
{question}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()
    return response.json()["response"].strip()
