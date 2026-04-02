from sqlalchemy import Column, String, DateTime, Integer, ForeignKey, Float
from sqlalchemy.sql import func
from app.database.database import Base
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

# Modèle SQLAlchemy
class RatingDB(Base):
    __tablename__ = "ratings"

    id = Column(Integer, primary_key=True, index=True)
    score = Column(Integer, nullable=False)  # 1-5
    comment = Column(String)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    rated_by = Column(String, nullable=False)  # email du manager
    created_at = Column(DateTime(timezone=True), server_default=func.now())

# Schémas Pydantic
class RatingCreate(BaseModel):
    score: int = Field(ge=1, le=5)
    comment: Optional[str] = None
    rated_by: str

class RatingUpdate(BaseModel):
    score: Optional[int] = Field(None, ge=1, le=5)
    comment: Optional[str] = None

class RatingResponse(BaseModel):
    id: int
    score: int
    comment: Optional[str]
    employee_id: int
    rated_by: str
    created_at: datetime

    class Config:
        from_attributes = True

class AverageRatingResponse(BaseModel):
    employee_id: int
    average_score: float
    total_ratings: int