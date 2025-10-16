from sqlalchemy import Column, Integer, String, ForeignKey, TIMESTAMP, Float
from sqlalchemy.sql import func
from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.database.connection import Base

class Sensor(Base):
    __tablename__ = 'Sensors_Info'
    
    sensor_id = Column(Integer, primary_key=True, autoincrement=True)
    sensor_name = Column(String(100), nullable=False)
    sensor_type = Column(String(50), nullable=False)
    sensor_manufacturer = Column(String(100), nullable=False)
    house_id = Column(Integer, ForeignKey('Houses.house_id'), nullable=False)
    sensor_unit = Column(String(100), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

class SensorBase(BaseModel):
    sensor_name: str
    sensor_type: str
    sensor_manufacturer: str
    house_id: int
    sensor_unit: str

class SensorCreate(SensorBase):
    pass

class SensorUpdate(BaseModel):
    sensor_name: str | None = None
    sensor_type: str | None = None
    sensor_manufacturer: str | None = None
    sensor_unit: str | None = None

class SensorResponse(SensorBase):
    sensor_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class SensorSchema(SensorBase):
    sensor_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class SensorData(Base):
    __tablename__ = 'Sensor_Data'

    data_id = Column(Integer, primary_key=True, autoincrement=True)
    sensor_id = Column(Integer, ForeignKey('Sensors_Info.sensor_id'), nullable=False)
    data_value = Column(Float, nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())

class SensorDataBase(BaseModel):
    sensor_id: int
    data_value: float

class SensorDataCreate(SensorDataBase):
    pass

class SensorDataSchema(SensorDataBase):
    data_id: int
    created_at: datetime

    class Config:
        from_attributes = True