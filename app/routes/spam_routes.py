# app/routes/spam_routes.py

from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import SpamRequestSchema, SpamResponse
from app.services.spam_service import process_spam_request
from app.auth import get_current_user
from app.models import User
from app.core.limiter import limiter

router = APIRouter(prefix="/spam", tags=["Spam Detection"])


@router.post("/predict", response_model=SpamResponse)
@limiter.limit("10/minute")
def predict_spam(
    request: Request,
    spam_data: SpamRequestSchema,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return process_spam_request(
        db,
        current_user,
        spam_data.input_text,
        spam_data.input_type
    )
