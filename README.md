🧠 Production RAG Application — Ask My Docs

A production-grade Retrieval-Augmented Generation (RAG) system for domain-specific question answering over internal enterprise documents such as:

📄 Product documentation
📑 Client proposals
🧾 Support tickets
📊 Internal knowledge bases

The system is designed for accuracy, traceability, and production reliability, combining hybrid retrieval, reranking, citation enforcement, and CI-gated evaluation pipelines.

🚀 Core Capabilities
🔎 1. Hybrid Retrieval System (BM25 + Vector Search)

The system uses a two-stage retrieval mechanism:

BM25 keyword-based search → lexical matching
Vector search → semantic similarity
hybrid_search.py combines both results

✔ Ensures high recall + semantic understanding
✔ Handles both keyword-heavy and contextual queries

🎯 2. Cross-Encoder Reranking

After initial retrieval:

Retrieved documents are passed through a cross-encoder reranker
Implemented in reranker.py
Reorders results based on true semantic relevance

✔ Improves precision of final context
✔ Reduces noise from retrieval stage

📚 3. Citation-Enforced RAG (No Hallucination Design)

Located in:

rag/rag_chat.py
rag/citations.py
rag/prompt.py

Features:

Every answer is grounded in retrieved chunks
Each response includes source citations
Prompt explicitly enforces:
No unsupported claims
Context-only answering

✔ Prevents hallucination
✔ Ensures traceability of answers

📦 4. Document Ingestion Pipeline

Located in:

services/ingestion/

Modules:

loader.py → Loads raw documents (PDF/text/support logs)
chunker.py → Splits documents into optimized chunks
embeddings.py → Generates vector embeddings
pipeline.py → Orchestrates full ingestion flow

✔ Converts raw enterprise data into searchable knowledge base

🤖 5. RAG Chat Engine

Located in:

services/rag/rag_chat.py

Responsibilities:

Accept user query
Run hybrid retrieval
Apply reranking
Build context window
Generate final LLM response
Attach citations

✔ Core intelligence layer of system

📊 6. Evaluation System (RAGAS-Based)

Located in:

services/evaluation/

Includes:

ragas_eval.py → Main evaluation runner
dataset.py → Ground truth dataset loader
eval_gate.py → CI evaluation logic
quality_gate.py → Performance threshold enforcement
cache.py → Cached evaluation results
Evaluation Metrics:
✅ Faithfulness (hallucination detection)
✅ Answer Relevancy
✅ Context Precision
✅ Context Recall

✔ Ensures measurable RAG quality
✔ Enables regression detection

⚙️ 7. CI-Gated Evaluation Pipeline

Located in:

.github/workflows/

On every push:

Runs full RAG evaluation
Computes RAGAS metrics
Checks quality thresholds
Blocks merge if performance drops

✔ Prevents regression
✔ Ensures production stability

🌐 8. API Layer

Located in:

app/api/

routes.py → API endpoints
main.py → FastAPI/entry service

Endpoints typically include:

/chat → Ask questions
/retrieve → Debug retrieval
/health → System status
🧠 9. Application Core

Located in:

app/

main.py → App entry point
chatbot.py → Chat orchestration layer
database.py → Metadata + persistence layer
rag.db → Local structured storage
🖥️ 10. Frontend (Streamlit UI)

Located in:

frontend/streamlit_app.py

Features:

Interactive chat interface
Real-time RAG responses
Citation display
Debug-friendly UI

✔ Simple interface for testing RAG pipeline

🔍 11. Retrieval Engine (Core Search Layer)

Located in:

services/retrieval/

Modules:

bm25.py → Keyword search engine
vector_search.py → Embedding-based retrieval
hybrid_search.py → Fusion of BM25 + vector search
reranker.py → Cross-encoder reranking

✔ Core search intelligence layer

🏗️ System Architecture
User Query
   ↓
Hybrid Retrieval (BM25 + Vector Search)
   ↓
Cross-Encoder Reranking
   ↓
Top-K Relevant Chunks
   ↓
RAG Prompt Builder
   ↓
LLM Generation
   ↓
Citation Enforcement Layer
   ↓
Final Answer (API / UI)
📁 Project Structure
enterprise-ai-rag/
│
├── app/
│   ├── api/
│   │   ├── routes.py
│   │   └── __init__.py
│   │
│   ├── chatbot.py
│   ├── database.py
│   ├── main.py
│   └── rag.db
│
├── services/
│   ├── ingestion/
│   │   ├── loader.py
│   │   ├── chunker.py
│   │   ├── embeddings.py
│   │   └── pipeline.py
│   │
│   ├── rag/
│   │   ├── rag_chat.py
│   │   ├── prompt.py
│   │   └── citations.py
│   │
│   ├── retrieval/
│   │   ├── bm25.py
│   │   ├── vector_search.py
│   │   ├── hybrid_search.py
│   │   └── reranker.py
│   │
│   └── evaluation/
│       ├── ragas_eval.py
│       ├── dataset.py
│       ├── eval_gate.py
│       ├── quality_gate.py
│       └── cache.py
│
├── frontend/
│   ├── streamlit_app.py
│   └── style.css
│
├── data/
│   ├── raw_docs/
│   ├── processed/
│
├── scripts/
├── tests/
├── .github/workflows/
├── .env
└── README.md
⚙️ Installation
git clone https://github.com/<your-username>/enterprise-ai-rag.git
cd enterprise-ai-rag
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
▶️ Running the Project
Start Backend
python app/main.py
Start UI
streamlit run frontend/streamlit_app.py
🧪 Run Evaluation
python services/evaluation/ragas_eval.py
📊 CI Quality Gates

Every push triggers:

Retrieval evaluation
RAGAS scoring
Quality threshold validation
Build pass/fail decision
🧠 Key Design Principles
📌 Grounded responses only (no hallucination)
📌 Hybrid retrieval for maximum accuracy
📌 Reranking for semantic precision
📌 Evaluation-driven development
📌 CI-enforced quality control
🧰 Tech Stack
Python
FAISS / Vector DB
BM25 (Rank-BM25)
Sentence Transformers
Cross Encoders
OpenAI / LLM APIs
RAGAS
FastAPI
Streamlit
GitHub Actions
🚀 Outcome

This system is a production-ready enterprise RAG pipeline that ensures:

✔ Accurate retrieval
✔ High-quality answers
✔ Evaluation-driven improvements
✔ CI-enforced reliability
✔ Fully traceable responses

👨‍💻 Author

Kanak K
AI Engineer — RAG Systems, LLM Applications, Production AI Pipelines

🏁 Final Note

This project is built as a real production RAG system, not a prototype:

Hybrid retrieval architecture
Reranking layer
Evaluation pipeline (RAGAS)
CI quality gates
Full API + UI separation
Enterprise-grade modular design