# app/services/spam_service.py

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.services.ml_client import get_prediction
from app.repositories.spam_repository import create_spam_request
from app.models import InputTypeEnum


def process_spam_request(
    db: Session,
    user,
    input_text: str,
    input_type  # receives InputType schema enum from route
):
    """
    Handles spam prediction business logic.
    """

    # Input validation (belt-and-suspenders on top of Pydantic schema)
    if not input_text or len(input_text.strip()) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Input text cannot be empty"
        )

    if len(input_text) > 5000:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Input text too long"
        )

    # Convert schema enum value → SQLAlchemy model enum
    # schemas.InputType and models.InputTypeEnum share the same string values
    try:
        db_input_type = InputTypeEnum(input_type.value)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid input_type: {input_type}"
        )

    # Call ML client (stub until ML team integrates their model)
    try:
        ml_result = get_prediction(input_text)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="ML service unavailable"
        )

    if not ml_result:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="ML service returned empty result"
        )

    # Persist to DB
    create_spam_request(
        db=db,
        user_id=user.id,
        input_text=input_text,
        input_type=db_input_type,
        prediction=ml_result["prediction"],
        confidence=ml_result["confidence"],
        model_version=ml_result["model_version"]
    )

    return {
        "prediction": ml_result["prediction"],
        "confidence": ml_result["confidence"],
        "model_version": ml_result["model_version"]
    }
