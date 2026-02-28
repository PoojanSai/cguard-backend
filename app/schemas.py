from pydantic import BaseModel, EmailStr, Field
from enum import Enum
from datetime import datetime
from typing import Optional


# ─── Shared Enum (matches models.InputTypeEnum) ──────────────────────────────
class InputType(str, Enum):
    TEXT = "TEXT"
    URL = "URL"


# ─── Auth Schemas ─────────────────────────────────────────────────────────────
class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=100)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    """Returned after signup — never leaks password_hash."""
    id: int
    name: str
    email: str
    created_at: datetime

    class Config:
        from_attributes = True  # replaces 'orm_mode' in Pydantic v2


class TokenResponse(BaseModel):
    """Returned after login."""
    access_token: str
    token_type: str = "bearer"


# ─── Spam Schemas ─────────────────────────────────────────────────────────────
class SpamRequestSchema(BaseModel):
    input_text: str = Field(..., min_length=1, max_length=5000)
    input_type: InputType


class SpamResponse(BaseModel):
    """Returned after a prediction call."""
    prediction: str       # e.g. 'Spam' or 'Not Spam' — ML model defines the label
    confidence: float
    model_version: str


# ─── History Schemas ──────────────────────────────────────────────────────────
class HistoryItem(BaseModel):
    """One row from the spam_requests table, safe to return to client."""
    id: int
    input_text: str
    input_type: str
    prediction: str       # string label from ML model
    confidence: float
    model_version: str
    created_at: datetime

    class Config:
        from_attributes = True
