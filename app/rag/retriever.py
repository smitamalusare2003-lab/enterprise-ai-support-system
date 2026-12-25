
from app.rag.embeddings import generate_embedding
from app.rag.ingest import collection


def search_documents(query: str, top_k: int = 3):
    """
    Search relevant documents from ChromaDB.
    """

    query_embedding = generate_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results
