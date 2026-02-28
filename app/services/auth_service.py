# app/services/auth_service.py

from sqlalchemy.orm import Session
from app.auth import hash_password, verify_password, create_access_token
from app.repositories.user_repository import get_user_by_email, create_user
from app.schemas import UserResponse, TokenResponse
from fastapi import HTTPException, status


def register_user(db: Session, name: str, email: str, password: str) -> UserResponse:
    """
    Handles user registration logic.
    Returns a safe UserResponse (no password_hash exposed).
    """

    existing_user = get_user_by_email(db, email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    hashed_pw = hash_password(password)

    new_user = create_user(
        db=db,
        name=name,
        email=email,
        hashed_password=hashed_pw
    )

    # Return schema — never the raw ORM object (would leak password_hash)
    return UserResponse.model_validate(new_user)


def authenticate_user(db: Session, email: str, password: str) -> TokenResponse:
    """
    Handles login logic and returns a JWT access token.
    """

    user = get_user_by_email(db, email)

    # Use a single generic message for both cases — prevents email enumeration
    if not user or not verify_password(password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    access_token = create_access_token(data={"sub": user.email})

    return TokenResponse(access_token=access_token, token_type="bearer")
