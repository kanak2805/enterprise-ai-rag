from app.services.ingestion.loader import load_documents

docs = load_documents(
    "data/raw_docs/Product_Guide.pdf"
)

print(len(docs))
print(docs[0].page_content[:500])