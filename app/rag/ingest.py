
import chromadb
from app.rag.embeddings import generate_embedding


# Initialize ChromaDB persistent storage
client = chromadb.PersistentClient(path="./chroma_db")

# Create or get document collection
collection = client.get_or_create_collection(
    name="support_documents"
)


def store_document(document_id: str, text: str):
    """
    Generate embedding and store document in ChromaDB.
    """

    embedding = generate_embedding(text)

    collection.upsert(
        ids=[document_id],
        documents=[text],
        embeddings=[embedding]
    )

    return {
        "message": "Document stored successfully",
        "document_id": document_id
    }
