from app.services.ingestion.embeddings import get_embedding_model

emb = get_embedding_model()
vec = emb.embed_query("hello world")

print("Embedding dimension:", len(vec))