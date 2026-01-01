from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_ingest_query_flow():
    # Ingest a dummy document
    ingest_payload = {"document_id": "test_doc",
                      "text": "This is a test document."}
    ingest_resp = client.post("/ingest", json=ingest_payload)
    assert ingest_resp.status_code == 200
    assert ingest_resp.json()["status"] == "success"

    # Query the dummy document
    query_payload = {"question": "test", "top_k": 1}
    query_resp = client.post("/query", json=query_payload)
    assert query_resp.status_code == 200
    assert "answer" in query_resp.json()
