# app/services/history_service.py

from sqlalchemy.orm import Session
from app.repositories.spam_repository import get_user_history
from app.schemas import HistoryItem
from typing import List


def get_user_prediction_history(db: Session, user_id: int) -> List[HistoryItem]:
    """
    Returns the authenticated user's spam prediction history.
    Results are serialized via HistoryItem schema (safe for API response).
    """

    history = get_user_history(db, user_id)

    return [HistoryItem.model_validate(item) for item in history]
