from app.services.retrieval.hybrid_search import (
    hybrid_search
)

from app.services.retrieval.reranker import (
    rerank
)

query = "What are electrode dimensions?"

results = hybrid_search(
    query
)

reranked = rerank(
    query,
    results
)

print(
    f"\nTop Results: {len(reranked)}\n"
)

for doc in reranked:

    print("=" * 80)

    print(
        doc.page_content[:500]
    )