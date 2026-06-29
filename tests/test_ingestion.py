from app.services.ingestion.loader import (
    load_documents
)

from app.services.ingestion.chunker import (
    chunk_documents
)

docs = load_documents(
    "data/raw_docs/Product_Guide.pdf"
)

print(
    f"Loaded Pages: {len(docs)}"
)

chunks = chunk_documents(
    docs
)

print(
    f"Total Chunks: {len(chunks)}"
)