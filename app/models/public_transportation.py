from pydantic import BaseModel
from typing import Optional, List

class BusStopBase(BaseModel):
    name: str
    latitude: float
    longitude: float

class BusStopCreate(BusStopBase):
    pass

class BusStopUpdate(BaseModel):
    name: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None

class BusStop(BusStopBase):
    id: int

    class Config:
        orm_mode = True

class BusStopResponse(BaseModel):
    id: int
    name: str
    latitude: float
    longitude: float

class BusRouteBase(BaseModel):
    route_number: str
    description: str

class BusRouteCreate(BusRouteBase):
    pass

class BusRouteUpdate(BaseModel):
    route_number: Optional[str] = None
    description: Optional[str] = None

class BusRoute(BusRouteBase):
    id: int
    stops: List[BusStop] = []

    class Config:
        orm_mode = True

class BusRouteResponse(BaseModel):
    id: int
    route_number: str
    description: str
    stops: List[BusStopResponse] = []