from sqlalchemy import Column, String, DateTime, Integer
from sqlalchemy.sql import func
from app.database.database import Base
from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

# Modèle SQLAlchemy
class EmployeeDB(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    level = Column(String, nullable=False)  # junior, senior, manager
    created_at = Column(DateTime(timezone=True), server_default=func.now())

# Schémas Pydantic
class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr
    level: str

class EmployeeUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    level: Optional[str] = None

class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    level: str
    created_at: datetime

    class Config:
        from_attributes = True