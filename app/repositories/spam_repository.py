# app/repositories/spam_repository.py

from sqlalchemy.orm import Session
from app.models import SpamRequest, InputTypeEnum
from typing import List


def create_spam_request(
    db: Session,
    user_id: int,
    input_text: str,
    input_type: InputTypeEnum,
    prediction: str,        # string label from ML model e.g. "Spam" / "Not Spam"
    confidence: float,
    model_version: str
) -> SpamRequest:
    new_request = SpamRequest(
        user_id=user_id,
        input_text=input_text,
        input_type=input_type,
        prediction=prediction,
        confidence=confidence,
        model_version=model_version
    )

    db.add(new_request)
    db.commit()
    db.refresh(new_request)

    return new_request


def get_user_history(db: Session, user_id: int) -> List[SpamRequest]:
    return (
        db.query(SpamRequest)
        .filter(SpamRequest.user_id == user_id)
        .order_by(SpamRequest.created_at.desc())
        .all()
    )
