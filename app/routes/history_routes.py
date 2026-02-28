from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.history_service import get_user_prediction_history
from app.auth import get_current_user
from app.models import User

router = APIRouter(prefix="/history", tags=["History"])


@router.get("/")
def get_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_user_prediction_history(db, current_user.id)
