import requests

OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_GENERATE_URL = f"{OLLAMA_BASE_URL}/api/generate"
OLLAMA_MODEL = "phi3:mini"


def check_ollama():
    try:
        r = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=2)
        r.raise_for_status()

        models = [m["name"] for m in r.json().get("models", [])]
        if OLLAMA_MODEL not in models:
            raise RuntimeError(f"Model '{OLLAMA_MODEL}' not found in Ollama")

    except Exception as e:
        raise RuntimeError(
            "Ollama is not running on http://localhost:11434"
        ) from e


def generate_answer(context: str, question: str) -> str:
    prompt = f"""
You are a helpful assistant answering questions strictly from the provided context.

Rules:
- If the answer is not in the context, say "I don't know".
- Be concise and factual.
- Do not hallucinate.

Context:
{context}

Question:
{question}

Answer:
"""

    response = requests.post(
        OLLAMA_GENERATE_URL,
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
        },
        timeout=120,
    )

    response.raise_for_status()
    return response.json()["response"].strip()
