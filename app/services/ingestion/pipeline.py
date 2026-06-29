from app.services.ingestion.loader import (
    load_documents
)

from app.services.ingestion.chunker import (
    chunk_documents
)

from app.services.ingestion.embeddings import (
    store_chunks
)


def run_ingestion_pipeline():

    print("Loading documents...")

    docs = load_documents(
        "data/raw_docs"
    )

    print(
        f"Loaded {len(docs)} pages"
    )

    chunks = chunk_documents(
        docs
    )

    print(
        f"Created {len(chunks)} chunks"
    )

    store_chunks(
        chunks
    )

    print(
        "Ingestion Complete"
    )

if __name__ == "__main__":
    run_ingestion_pipeline()