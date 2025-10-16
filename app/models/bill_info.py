from sqlalchemy import Column, Integer, String, DECIMAL, Date, Enum, ForeignKey, TIMESTAMP
from sqlalchemy.sql import func
from pydantic import BaseModel
from datetime import date, datetime
from decimal import Decimal
from enum import Enum as PyEnum
from app.database.connection import Base

class BillTypeEnum(str, PyEnum):
    gas = 'gas'
    electricity = 'electricity'

class AccessLevelEnum(str, PyEnum):
    owner_only = 'owner_only'
    shared = 'shared'
    public = 'public'

class Bill(Base):
    __tablename__ = 'Bill_Info'
    
    bill_id = Column(Integer, primary_key=True, autoincrement=True)
    bill_name = Column(String(100), nullable=False)
    bill_type = Column(Enum('gas', 'electricity'), nullable=False)
    total_consumption = Column(DECIMAL(10, 2), nullable=False, default=0.00)
    amount = Column(DECIMAL(10, 2), nullable=False, default=0.00)
    house_id = Column(Integer, ForeignKey('Houses.house_id'), nullable=False)
    user_id = Column(Integer, ForeignKey('users.user_id'), nullable=False)
    access_level = Column(Enum('owner_only', 'shared', 'public'), default='owner_only')
    due_date = Column(Date)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

class BillBase(BaseModel):
    bill_name: str
    bill_type: BillTypeEnum
    total_consumption: Decimal
    amount: Decimal
    house_id: int
    user_id: int
    access_level: AccessLevelEnum
    due_date: date

class BillCreate(BillBase):
    pass

class BillUpdate(BaseModel):
    bill_name: str | None = None
    bill_type: BillTypeEnum | None = None
    total_consumption: Decimal | None = None
    amount: Decimal | None = None
    access_level: AccessLevelEnum | None = None
    due_date: date | None = None

class BillSchema(BillBase):
    bill_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True