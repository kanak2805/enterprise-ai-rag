from app.services.retrieval.vector_search import vector_search

docs = vector_search(
    "What is this document about?",
    k=3
)

print(f"Retrieved {len(docs)} docs\n")

for i, doc in enumerate(docs):
    print("=" * 50)
    print("DOC", i + 1)
    print(doc.metadata)
    print(doc.page_content[:300])