from sqlalchemy import Column, Integer, String, DECIMAL, ForeignKey, TIMESTAMP, Text
from sqlalchemy.sql import func
from pydantic import BaseModel
from datetime import datetime
from app.database.connection import Base

class House(Base):
    __tablename__ = 'Houses'
    
    house_id = Column(Integer, primary_key=True, autoincrement=True)
    house_name = Column(String(100), nullable=False)
    address = Column(String(255), nullable=False)
    zip_code = Column(String(10), nullable=False)
    city = Column(String(100), nullable=False)
    image = Column(Text, nullable=True)
    owner_id = Column(Integer, ForeignKey('users.user_id'), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

class HouseBase(BaseModel):
    house_name: str
    address: str
    zip_code: str
    city: str
    image: str | None = None
    owner_id: int

class HouseCreate(HouseBase):
    pass

class HouseUpdate(BaseModel):
    house_name: str | None = None
    address: str | None = None
    zip_code: str | None = None
    city: str | None = None
    image: str | None = None

class HouseResponse(HouseBase):
    house_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class HouseSchema(HouseBase):
    house_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True