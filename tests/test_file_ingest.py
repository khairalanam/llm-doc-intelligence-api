from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_file_ingest_pdf():
    with open(r"tests\sample.pdf", "rb") as f:
        files = {"file": ("sample.pdf", f, "application/pdf")}
        response = client.post("/ingest-file", files=files)
    assert response.status_code == 200
    assert "status" in response.json()
