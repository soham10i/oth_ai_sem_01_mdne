from sqlalchemy import Column, Integer, ForeignKey, TIMESTAMP
from sqlalchemy.sql import func
from pydantic import BaseModel
from datetime import datetime
from app.database.connection import Base

class Resident(Base):
    __tablename__ = 'Residents'
    
    resident_id = Column(Integer, primary_key=True, autoincrement=True)
    house_id = Column(Integer, ForeignKey('Houses.house_id', ondelete='CASCADE'), nullable=False)
    user_id = Column(Integer, ForeignKey('users.user_id', ondelete='CASCADE'), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

class ResidentBase(BaseModel):
    house_id: int
    user_id: int

class ResidentCreate(ResidentBase):
    pass

class ResidentUpdate(BaseModel):
    house_id: int | None = None
    user_id: int | None = None

class ResidentResponse(ResidentBase):
    resident_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class ResidentSchema(ResidentBase):
    resident_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True