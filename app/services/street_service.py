from sqlalchemy.orm import Session
from app.models.street import StreetCreate
from app.database.models import Street

def create_street(db: Session, street: StreetCreate):
    db_street = Street(**street.dict())
    db.add(db_street)
    db.commit()
    db.refresh(db_street)
    return db_street

def get_street(db: Session, street_id: int):
    return db.query(Street).filter(Street.id == street_id).first()

def get_streets(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Street).offset(skip).limit(limit).all()

def update_street(db: Session, street_id: int, street: StreetCreate):
    db_street = db.query(Street).filter(Street.id == street_id).first()
    if db_street:
        for key, value in street.dict().items():
            setattr(db_street, key, value)
        db.commit()
        db.refresh(db_street)
    return db_street

def delete_street(db: Session, street_id: int):
    db_street = db.query(Street).filter(Street.id == street_id).first()
    if db_street:
        db.delete(db_street)
        db.commit()
    return db_street