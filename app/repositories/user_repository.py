# app/repositories/user_repository.py

from sqlalchemy.orm import Session
from app.models import User


def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def create_user(db: Session, name: str, email: str, hashed_password: str):
    new_user = User(
        name=name,
        email=email,
        password_hash=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
