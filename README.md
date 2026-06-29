# 🧠 Enterprise AI RAG Application — Ask My Docs

A **production-grade Retrieval-Augmented Generation (RAG)** system that enables accurate question answering over enterprise knowledge sources such as product documentation, client proposals, support tickets, and internal knowledge bases.

The project demonstrates a complete production-ready RAG architecture featuring **hybrid retrieval**, **cross-encoder reranking**, **citation enforcement**, **evaluation with RAGAS**, **observability**, and **CI/CD quality gates**.

---

## ✨ Features

* 🔎 Hybrid Retrieval (BM25 + Vector Search)
* 🎯 Cross-Encoder Reranking
* 📚 Citation-Enforced Responses
* 🤖 FastAPI Backend
* 🖥️ Streamlit Chat Interface
* 📊 RAGAS Evaluation Pipeline
* 📈 Observability Dashboard
* ⚡ Latency & Cost Tracking
* 🧪 CI-Gated Quality Checks
* 📄 Modular Enterprise Architecture

---

# 🏗️ Architecture

```text
                        User Query
                            │
                            ▼
              Hybrid Retrieval (BM25 + Vector)
                            │
                            ▼
                 Cross-Encoder Reranker
                            │
                            ▼
                  Top Relevant Chunks
                            │
                            ▼
                  Prompt Construction
                            │
                            ▼
                    Large Language Model
                            │
                            ▼
                 Citation Enforcement Layer
                            │
                            ▼
                  Final Grounded Response
```

---

# 📂 Project Structure

```text
enterprise-ai-rag/
│
├── app/
│   ├── api/
│   ├── services/
│   │   ├── ingestion/
│   │   ├── retrieval/
│   │   ├── rag/
│   │   ├── evaluation/
│   │   └── observability/
│   ├── chatbot.py
│   ├── database.py
│   └── main.py
│
├── frontend/
│   ├── streamlit_app.py
│   └── pages/
│
├── data/
│   ├── raw_docs/
│   ├── evaluation/
│   └── vector_db/
│
├── monitoring/
│   ├── docker-compose.yml
│   └── prometheus.yml
│
├── scripts/
├── tests/
├── .github/workflows/
├── requirements.txt
└── README.md
```

---

# 🚀 Core Components

## 1. Hybrid Retrieval

The retrieval pipeline combines:

* BM25 keyword search
* Dense vector similarity search
* Hybrid score fusion

### Benefits

* High recall
* Better semantic understanding
* Improved retrieval accuracy

---

## 2. Cross-Encoder Reranking

Retrieved documents are reranked using a Cross Encoder model before being sent to the LLM.

Benefits:

* Higher precision
* Better context quality
* Reduced retrieval noise

---

## 3. Citation-Enforced Generation

The generation layer only answers using retrieved context.

Features include:

* Source citations
* Grounded responses
* Hallucination prevention
* Context-only prompting

---

## 4. Document Ingestion Pipeline

The ingestion service converts enterprise documents into searchable embeddings.

Pipeline:

```
Raw Documents
      │
      ▼
Document Loader
      │
      ▼
Chunking
      │
      ▼
Embedding Generation
      │
      ▼
Vector Database
```

Supported modules:

* Document Loader
* Chunking
* Embedding Generation
* Index Builder

---

## 5. RAG Chat Engine

The chat engine performs:

1. Query processing
2. Hybrid retrieval
3. Cross-encoder reranking
4. Prompt generation
5. LLM response generation
6. Citation attachment

---

## 6. Evaluation Pipeline

Evaluation is implemented using **RAGAS**.

Metrics include:

* Faithfulness
* Answer Relevancy
* Context Precision
* Context Recall

The evaluation pipeline enables continuous quality measurement and regression detection.

---

## 7. Observability

The project includes production-focused observability.

Tracked metrics include:

* Request latency (P50, P95, P99)
* Cost per request
* Citation coverage
* Failure rate
* Request count

Monitoring components:

* Prometheus metrics
* Dashboard endpoints
* Logging middleware

---

## 8. Continuous Integration

GitHub Actions automatically performs:

* Unit testing
* Retrieval validation
* RAG evaluation
* Quality gate checks

The build fails automatically if evaluation metrics fall below configured thresholds.

---

# 🛠️ Technology Stack

| Category       | Technologies          |
| -------------- | --------------------- |
| Language       | Python                |
| API            | FastAPI               |
| UI             | Streamlit             |
| Vector Search  | ChromaDB / FAISS      |
| Keyword Search | BM25                  |
| Embeddings     | Sentence Transformers |
| Reranking      | Cross Encoder         |
| LLM            | OpenAI API            |
| Evaluation     | RAGAS                 |
| Monitoring     | Prometheus            |
| CI/CD          | GitHub Actions        |

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/enterprise-ai-rag.git
cd enterprise-ai-rag
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

### macOS / Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

Example:

```env
OPENAI_API_KEY=your_api_key
CHROMA_DB_PATH=data/vector_db
```

---

# ▶️ Build the Vector Index

```bash
python scripts/build_index.py
```

---

# ▶️ Run the Backend

```bash
uvicorn app.main:app --reload
```

Backend:

```
http://localhost:8000
```

---

# ▶️ Run the Frontend

```bash
streamlit run frontend/streamlit_app.py
```

Frontend:

```
http://localhost:8501
```

---

# 🧪 Run Tests

```bash
pytest
```

---

# 📊 Run Evaluation

```bash
python app/services/evaluation/ragas_eval.py
```

---

# 📈 Observability Dashboard

The observability module tracks:

* P50 latency
* P95 latency
* P99 latency
* Average response time
* Cost per request
* Citation coverage
* Failure rate

These metrics are exposed for Prometheus monitoring.

---

# 🎯 Design Principles

* Grounded generation only
* Hybrid retrieval architecture
* Citation-first responses
* Evaluation-driven development
* Production-ready observability
* Modular codebase
* CI-enforced quality

---

# 🚀 Future Improvements

* Redis caching
* Kubernetes deployment
* Docker Compose production setup
* Authentication & RBAC
* Multi-document collections
* Multi-tenant support
* LangSmith tracing
* Grafana dashboards

---

# 👨‍💻 Author

**Kanak K**

AI Engineer

Specializing in:

* Retrieval-Augmented Generation (RAG)
* Large Language Models
* Production AI Systems
* FastAPI
* Enterprise Search
* MLOps & Observability

---

# 📄 License

This project is intended for educational and portfolio purposes.
