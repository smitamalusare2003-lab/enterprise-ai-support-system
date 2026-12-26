from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.api.auth import get_current_user
from app.database import get_db
from app.features.duplicate import find_duplicate
from app.models.ticket import Ticket
from app.models.user import User
from app.rag.generator import NOT_FOUND
from app.rag.ingest import store_document
from app.rag.pipeline import rag_pipeline


router = APIRouter(
    prefix="/documents",
    tags=["AI Document & RAG"]
)


class DocumentRequest(BaseModel):
    document_id: str = Field(..., min_length=1)
    text: str = Field(..., min_length=1)


class QuestionRequest(BaseModel):
    question: str = Field(..., min_length=3)


@router.post("/upload", dependencies=[Depends(get_current_user)])
def upload_document(request: DocumentRequest):
    try:
        return store_document(request.document_id, request.text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/ask")
def ask_question(
    request: QuestionRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        result = rag_pipeline(request.question)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    result["ticket_created"] = False

    if NOT_FOUND in result["answer"]:
        existing = find_duplicate(db, current_user.id, request.question)
        if existing:
            result["duplicate"] = True
            result["ticket_id"] = existing.id
        else:
            ticket = Ticket(
                title=request.question[:200],
                description=request.question,
                category="Unanswered",
                user_id=current_user.id,
            )
            db.add(ticket)
            db.commit()
            db.refresh(ticket)
            result["ticket_created"] = True
            result["ticket_id"] = ticket.id

    return result