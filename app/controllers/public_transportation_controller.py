from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.models.public_transportation import BusStopCreate, BusStopResponse, BusRouteCreate, BusRouteResponse
from app.services import public_transportation_service
from app.database.connection import get_db
from app.services.auth_service import get_current_user
from app.models.user import User

router = APIRouter()

def check_admin_user(current_user: User):
    if current_user.user_type != 'admin':
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail="Only admin can perform this action")

@router.post("/bus_stops/add", response_model=BusStopResponse, status_code=status.HTTP_201_CREATED)
def add_bus_stop(bus_stop: BusStopCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    return public_transportation_service.create_bus_stop(db=db, bus_stop=bus_stop)

@router.get("/bus_stops/fetchAll", response_model=List[BusStopResponse])
def fetch_all_bus_stops(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    bus_stops = public_transportation_service.get_bus_stops(db, skip=skip, limit=limit)
    return bus_stops

@router.get("/bus_stops/fetch/{bus_stop_id}", response_model=BusStopResponse)
def fetch_bus_stop(bus_stop_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    db_bus_stop = public_transportation_service.get_bus_stop(db, bus_stop_id=bus_stop_id)
    if db_bus_stop is None:
        raise HTTPException(status_code=404, detail="Bus stop not found")
    return db_bus_stop

@router.post("/bus_routes/add", response_model=BusRouteResponse, status_code=status.HTTP_201_CREATED)
def add_bus_route(bus_route: BusRouteCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    return public_transportation_service.create_bus_route(db=db, bus_route=bus_route)

@router.get("/bus_routes/fetchAll", response_model=List[BusRouteResponse])
def fetch_all_bus_routes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    bus_routes = public_transportation_service.get_bus_routes(db, skip=skip, limit=limit)
    return bus_routes

@router.get("/bus_routes/fetch/{bus_route_id}", response_model=BusRouteResponse)
def fetch_bus_route(bus_route_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    db_bus_route = public_transportation_service.get_bus_route(db, bus_route_id=bus_route_id)
    if db_bus_route is None:
        raise HTTPException(status_code=404, detail="Bus route not found")
    return db_bus_route

@router.post("/bus_routes/add_stop_to_route")
def add_stop_to_route(route_id: int, stop_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    db_bus_route = public_transportation_service.add_stop_to_route(db, route_id=route_id, stop_id=stop_id)
    if db_bus_route is None:
        raise HTTPException(status_code=404, detail="Bus route or stop not found")
    return db_bus_route