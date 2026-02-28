from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship
from app.database import Base
import enum
from datetime import datetime


class InputTypeEnum(enum.Enum):
    TEXT = "TEXT"
    URL = "URL"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    requests = relationship("SpamRequest", back_populates="user")


class SpamRequest(Base):
    __tablename__ = "spam_requests"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    input_text = Column(Text, nullable=False)
    input_type = Column(Enum(InputTypeEnum), nullable=False)

    # NOTE: prediction is stored as bool (True = spam, False = not spam).
    # The ML model (to be integrated by the ML team) MUST return:
    #   { "prediction": bool, "confidence": float, "model_version": str }
    # See app/services/ml_client.py for the contract.
    prediction = Column(String, nullable=False)    # e.g. "Spam" or "Not Spam" — ML team defines labels
    confidence = Column(Float, nullable=False)
    model_version = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)

    user = relationship("User", back_populates="requests")
