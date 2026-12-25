
from app.rag.retriever import search_documents
from app.rag.generator import generate_answer


def rag_pipeline(query: str):
    """
    Complete Retrieval Augmented Generation pipeline.
    """

    results = search_documents(query, top_k=3)

    documents = results.get("documents", [[]])[0]

    answer = generate_answer(query, documents)

    return {
        "question": query,
        "retrieved_documents": documents,
        "answer": answer
    }
