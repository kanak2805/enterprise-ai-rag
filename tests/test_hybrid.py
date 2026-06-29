from app.services.retrieval.hybrid_search import (
    hybrid_search
)

results = hybrid_search(
    "What are electrode dimensions?"
)

print(
    f"\nRetrieved {len(results)} chunks\n"
)

for doc in results[:5]:

    print("=" * 80)

    print(
        doc.page_content[:500]
    )