from app.services.retrieval.bm25 import (
    bm25_search
)

results = bm25_search(
    "What is welding electrode?"
)

for r in results:

    print("=" * 80)

    print(
        r.page_content[:500]
    )