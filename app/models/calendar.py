from sqlalchemy import (Column, DateTime, Enum, ForeignKey, Integer, String,
                        TIMESTAMP)
from sqlalchemy.sql import func
from pydantic import BaseModel
from datetime import datetime
from enum import Enum as PyEnum
from app.database.connection import Base

class AccessLevelEnum(str, PyEnum):
    owner_only = 'owner_only'
    shared = 'shared'
    public = 'public'

class Calendar(Base):
    __tablename__ = 'Calendars'

    calendar_id = Column(Integer, primary_key=True, autoincrement=True)
    calendar_name = Column(String(100), nullable=False)
    description = Column(String(255))
    user_id = Column(Integer, ForeignKey('users.user_id'), nullable=False)
    access_level = Column(Enum('owner_only', 'shared', 'public'), default='owner_only')
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

class CalendarBase(BaseModel):
    calendar_name: str
    description: str | None = None
    access_level: AccessLevelEnum

class CalendarCreate(CalendarBase):
    user_id: int

class CalendarUpdate(BaseModel):
    calendar_name: str | None = None
    description: str | None = None
    access_level: AccessLevelEnum | None = None

class CalendarSchema(CalendarBase):
    calendar_id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class CalendarEvent(Base):
    __tablename__ = 'Calendar_Events'

    event_id = Column(Integer, primary_key=True, autoincrement=True)
    event_name = Column(String(100), nullable=False)
    description = Column(String(255))
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    calendar_id = Column(Integer, ForeignKey('Calendars.calendar_id'), nullable=False)
    user_id = Column(Integer, ForeignKey('users.user_id'), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

class CalendarEventBase(BaseModel):
    event_name: str
    description: str | None = None
    start_time: datetime
    end_time: datetime
    calendar_id: int
    user_id: int

class CalendarEventCreate(CalendarEventBase):
    pass

class CalendarEventUpdate(BaseModel):
    event_name: str | None = None
    description: str | None = None
    start_time: datetime | None = None
    end_time: datetime | None = None

class CalendarEventSchema(CalendarEventBase):
    event_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class CalendarEventShare(Base):
    __tablename__ = 'Calendar_Event_Shares'

    share_id = Column(Integer, primary_key=True, autoincrement=True)
    event_id = Column(Integer, ForeignKey('Calendar_Events.event_id'), nullable=False)
    shared_with_user_id = Column(Integer, ForeignKey('users.user_id'), nullable=False)
    access_level = Column(Enum('read', 'write'), default='read')
    created_at = Column(TIMESTAMP, server_default=func.now())

class CalendarEventShareBase(BaseModel):
    event_id: int
    shared_with_user_id: int
    access_level: str

class CalendarEventShareCreate(CalendarEventShareBase):
    pass

class CalendarEventShareUpdate(BaseModel):
    access_level: str

class CalendarEventShareSchema(CalendarEventShareBase):
    share_id: int
    created_at: datetime

    class Config:
        from_attributes = True