import math

from app.models.ticket import Ticket
from app.rag.embeddings import generate_embedding

SIMILARITY_THRESHOLD = 0.80


def similarity(first: str, second: str) -> float:
    a = generate_embedding(first)
    b = generate_embedding(second)
    dot = sum(x * y for x, y in zip(a, b))
    norm = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return dot / norm


def find_duplicate(db, user_id: int, text: str):
    """Return the user's most similar open ticket, or None."""
    tickets = db.query(Ticket).filter(
        Ticket.user_id == user_id,
        Ticket.status.in_(["open", "in_progress"]),
    ).all()

    best_ticket, best_score = None, 0.0
    for ticket in tickets:
        score = similarity(text, ticket.description)
        if score > best_score:
            best_ticket, best_score = ticket, score

    return best_ticket if best_score >= SIMILARITY_THRESHOLD else None