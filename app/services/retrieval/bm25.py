from rank_bm25 import BM25Okapi

from app.services.ingestion.loader import load_documents
from app.services.ingestion.chunker import chunk_documents


def bm25_search(
    query,
    k=10
):

    docs = load_documents(
        "data/raw_docs"
    )

    chunks = chunk_documents(
        docs
    )

    corpus = [
        chunk.page_content
        for chunk in chunks
    ]

    tokenized_corpus = [
        text.split()
        for text in corpus
    ]

    bm25 = BM25Okapi(
        tokenized_corpus
    )

    scores = bm25.get_scores(
        query.split()
    )

    ranked = sorted(
        zip(chunks, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return [
        item[0]
        for item in ranked[:k]
    ]