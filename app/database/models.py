from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table, DECIMAL, TIMESTAMP, func
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

bus_route_stop_association = Table(
    'bus_route_stop_association',
    Base.metadata,
    Column('bus_route_id', Integer, ForeignKey('BusRoute.id')),
    Column('bus_stop_id', Integer, ForeignKey('BusStop.id'))
)

class Street(Base):
    __tablename__ = 'Street'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    city = Column(String(255), nullable=False)
    postal_code = Column(String(255), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

class BusStop(Base):
    __tablename__ = 'BusStop'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    latitude = Column(DECIMAL(9, 6), nullable=False)
    longitude = Column(DECIMAL(9, 6), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

class BusRoute(Base):
    __tablename__ = 'BusRoute'
    id = Column(Integer, primary_key=True, index=True)
    route_number = Column(String(255), nullable=False)
    description = Column(String(255))
    stops = relationship("BusStop", secondary=bus_route_stop_association)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

class TrashBin(Base):
    __tablename__ = 'TrashBin'
    id = Column(Integer, primary_key=True, index=True)
    location = Column(String(255), nullable=False)
    capacity = Column(Float, nullable=False)
    fill_level = Column(Float, nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())