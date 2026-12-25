
from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.tickets import router as tickets_router
from app.api.documents import router as documents_router

from app.database import Base, engine
from app.models.user import User
from app.models.ticket import Ticket
from app.models.document import Document

app = FastAPI(
    title="Enterprise AI Support & Automation System",
    version="1.0.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Register API routers
app.include_router(auth_router)
app.include_router(tickets_router)
app.include_router(documents_router)


@app.get("/")
def home():
    return {
        "message": "AI Support System chalu ahe",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
