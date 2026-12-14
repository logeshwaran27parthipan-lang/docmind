import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.document import Document
from app.schemas.document import DocumentCreate


def create_document(db: Session, data: DocumentCreate, owner_id: uuid.UUID) -> Document:
    document = Document(owner_id=owner_id, title=data.title, content=data.content)
    db.add(document)
    db.commit()
    db.refresh(document)
    return document


def get_document(
    db: Session, document_id: uuid.UUID, owner_id: uuid.UUID
) -> Document | None:
    query = select(Document).where(
        Document.id == document_id, Document.owner_id == owner_id
    )
    return db.scalar(query)


def list_documents(
    db: Session, owner_id: uuid.UUID, skip: int = 0, limit: int = 20
) -> list[Document]:
    query = (
        select(Document)
        .where(Document.owner_id == owner_id)
        .order_by(Document.created_at.desc())
        .offset(skip)
        .limit(limit)
    )
    return list(db.scalars(query))