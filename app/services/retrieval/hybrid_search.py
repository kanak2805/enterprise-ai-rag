from app.services.retrieval.vector_search import (
    vector_search
)

from app.services.retrieval.bm25 import (
    bm25_search
)


def hybrid_search(
    query,
    k=3
):

    vector_results = vector_search(
        query,
        k=k
    )

    bm25_results = bm25_search(
        query,
        k=k
    )

    combined = {}

    for doc in vector_results:

        combined[
            doc.page_content
        ] = doc

    for doc in bm25_results:

        combined[
            doc.page_content
        ] = doc

    return list(
        combined.values()
    )