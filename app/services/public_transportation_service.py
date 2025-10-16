from sqlalchemy.orm import Session
from app.models.public_transportation import BusStopCreate, BusRouteCreate
from app.database.models import BusStop, BusRoute, bus_route_stop_association

def create_bus_stop(db: Session, bus_stop: BusStopCreate):
    db_bus_stop = BusStop(**bus_stop.dict())
    db.add(db_bus_stop)
    db.commit()
    db.refresh(db_bus_stop)
    return db_bus_stop

def get_bus_stop(db: Session, bus_stop_id: int):
    return db.query(BusStop).filter(BusStop.id == bus_stop_id).first()

def get_bus_stops(db: Session, skip: int = 0, limit: int = 100):
    return db.query(BusStop).offset(skip).limit(limit).all()

def create_bus_route(db: Session, bus_route: BusRouteCreate):
    db_bus_route = BusRoute(route_number=bus_route.route_number, description=bus_route.description)
    db.add(db_bus_route)
    db.commit()
    db.refresh(db_bus_route)
    return db_bus_route

def get_bus_route(db: Session, bus_route_id: int):
    return db.query(BusRoute).filter(BusRoute.id == bus_route_id).first()

def get_bus_routes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(BusRoute).offset(skip).limit(limit).all()

def add_stop_to_route(db: Session, route_id: int, stop_id: int):
    route = db.query(BusRoute).filter(BusRoute.id == route_id).first()
    stop = db.query(BusStop).filter(BusStop.id == stop_id).first()
    if route and stop:
        route.stops.append(stop)
        db.commit()
        db.refresh(route)
    return route