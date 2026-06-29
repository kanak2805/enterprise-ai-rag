from app.services.ingestion.loader import (
    load_documents
)

from app.services.ingestion.chunker import (
    chunk_documents
)

docs = load_documents(
    "data/raw_docs"
)

chunks = chunk_documents(
    docs
)

print(
    chunks[0].metadata
)