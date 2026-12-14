from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password
from app.models.user import User
from app.repositories import user as user_repo
from app.schemas.user import UserCreate


class EmailAlreadyRegistered(Exception):
    pass


def register_user(db: Session, data: UserCreate) -> User:
    if user_repo.get_user_by_email(db, data.email):
        raise EmailAlreadyRegistered
    return user_repo.create_user(db, data.email, hash_password(data.password))


def authenticate(db: Session, email: str, password: str) -> User | None:
    user = user_repo.get_user_by_email(db, email)
    if user is None or not verify_password(password, user.hashed_password):
        return None
    return user