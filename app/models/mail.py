from sqlalchemy import Column, Integer, String, Enum, ForeignKey, TIMESTAMP, Text
from sqlalchemy.sql import func
from pydantic import BaseModel
from datetime import datetime
from enum import Enum as PyEnum
from typing import Optional
from app.database.connection import Base

class MailStatusEnum(str, PyEnum):
    pending = 'pending'
    sent = 'sent'
    failed = 'failed'

class Mail(Base):
    __tablename__ = 'Mail'
    
    mail_id = Column(Integer, primary_key=True, autoincrement=True)
    sender_id = Column(Integer, ForeignKey('users.user_id'), nullable=False)
    recipient_id = Column(Integer, ForeignKey('users.user_id'), nullable=False)
    subject = Column(String(255), nullable=False)
    body = Column(Text, nullable=False)
    status = Column(Enum('pending', 'sent', 'failed'), default='pending')
    created_at = Column(TIMESTAMP, server_default=func.now())
    sent_at = Column(TIMESTAMP, nullable=True)

class MailBase(BaseModel):
    sender_id: int
    recipient_id: int
    subject: str
    body: str

class MailCreate(MailBase):
    pass

class MailUpdate(BaseModel):
    status: MailStatusEnum

class MailSchema(MailBase):
    mail_id: int
    status: MailStatusEnum
    created_at: datetime
    sent_at: datetime | None = None

    class Config:
        from_attributes = True

class UserMailCreate(BaseModel):
    recipient_id: int
    subject: str
    body: str

class UserMailResponse(BaseModel):
    mail_id: int
    sender_id: int
    recipient_id: int
    subject: str
    body: str
    status: str
    created_at: datetime
    sent_at: Optional[datetime] = None

    class Config:
        from_attributes = True