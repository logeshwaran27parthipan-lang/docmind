import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.document import Document
from app.schemas.document import DocumentCreate


def create_document(db: Session, data: DocumentCreate) -> Document:
    document = Document(title=data.title, content=data.content)
    db.add(document)
    db.commit()
    db.refresh(document)
    return document


def get_document(db: Session, document_id: uuid.UUID) -> Document | None:
    return db.get(Document, document_id)


def list_documents(db: Session, skip: int = 0, limit: int = 20) -> list[Document]:
    query = select(Document).order_by(Document.created_at.desc()).offset(skip).limit(limit)
    return list(db.scalars(query))