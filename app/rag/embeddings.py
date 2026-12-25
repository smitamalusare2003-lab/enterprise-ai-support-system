
from sentence_transformers import SentenceTransformer


# Load the sentence embedding model
MODEL_NAME = "all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)


def generate_embedding(text: str):
    """
    Convert text into a numerical vector (embedding).
    """
    embedding = model.encode(text)

    return embedding.tolist()
