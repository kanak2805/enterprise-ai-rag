from app.services.ingestion.embeddings import (
    load_vectorstore
)


def vector_search(
    query,
    k=10
):

    vectorstore = load_vectorstore()

    results = vectorstore.similarity_search(
        query,
        k=k
    )

    return results