# 📄 LLM Document Intelligence (RAG System)

A **self-hosted AI document intelligence system** built from scratch using FastAPI, FAISS, and local LLMs via Ollama.
The system ingests documents, creates vector embeddings, and answers user questions using **Retrieval-Augmented Generation (RAG)**.

This project focuses on **end-to-end AI integration**, not just model usage — covering ingestion, embedding, retrieval, caching, and inference.

## 🚀 Features

- 📥 **Text & PDF ingestion**
- 🧠 **Vector search using FAISS**
- 🔎 **Retrieval-Augmented Generation (RAG)**
- ⚡ **Embedding & answer caching**
- 📊 **Basic ingestion & query metrics**
- 🧪 **Automated tests (pytest)**
- 🧩 **Modular & extensible architecture**
- 📖 **Interactive API via Swagger UI**

## 🏗️ Architecture Overview

```text
User Query
   ↓
Query Embedding
   ↓
FAISS Vector Search
   ↓
Relevant Chunks
   ↓
Prompt Construction
   ↓
Local LLM (Ollama)
   ↓
Final Answer
```

## 🛠️ Tech Stack

| Component    | Technology            |
| ------------ | --------------------- |
| Backend API  | FastAPI               |
| Vector Store | FAISS                 |
| Embeddings   | Sentence Transformers |
| LLM Runtime  | Ollama (local)        |
| Models Used  | mistral, phi3:mini    |
| Caching      | Python LRU Cache      |
| Testing      | pytest                |
| API Docs     | Swagger UI            |

## 📂 Project Structure

```text
llm-doc-intelligence/
├── app/
│   ├── api/          # FastAPI routes
│   ├── core/         # LLM, embeddings, vector store, cache
│   ├── utils/        # Chunking & helpers
│   ├── models/       # Pydantic schemas
│   └── main.py       # FastAPI app
├── data/
│   ├── faiss.index
│   └── chunks.pkl
├── tests/
│   ├── test_api.py
│   ├── test_core.py
│   └── test_file_ingest.py
├── requirements.txt
└── README.md
```

## ⚙️ Setup & Installation

### 1️⃣ Prerequisites

- Python **3.10+**
- **Ollama** installed and running
  👉 [https://ollama.com](https://ollama.com)

Pull a model:

```bash
ollama pull phi3:mini
```

### 2️⃣ Install Dependencies

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

### 3️⃣ Run the Application

```bash
uvicorn app.main:app --host 127.0.0.1 --port 8000
# or
uv run main.py
```

Open:

```cmd
http://localhost:8000/docs
```

## 📡 API Endpoints

### Health Check

```bash
GET /health
```

### Ingest Raw Text

```bash
POST /ingest
```

### Ingest File (PDF / TXT)

```bash
POST /ingest-file
```

### Query Documents

```bash
POST /query
```

### Statistics

```bash
GET /stats
```

## 🧪 Running Tests

```bash
pytest
```

All core components and API routes are covered.

## ⚡ Performance Notes

- First LLM response may take **30–90 seconds** (model warm-up)
- Subsequent or cached queries are significantly faster
- Large PDFs may increase latency
- Caching avoids repeated inference for identical queries

## ⚠️ Limitations

- Uses **local LLMs only** (not cloud-hosted)
- High latency on first inference
- Not optimized for large concurrent user loads
- No authentication or access control
- No UI beyond Swagger API

## 📜 License

[MIT License](LICENSE)

## 🙌 Acknowledgements

- FAISS by Meta
- Ollama for local LLM runtime
- FastAPI ecosystem
