from app.services.retrieval.vector_search import (
    vector_search
)

results = vector_search(
    "What is RAG?"
)

print()

for doc in results:

    print("=" * 80)

    print(
        doc.page_content[:500]
    )