import pymysql
from app.database.connection import get_connection
from app.models.house import HouseCreate
from fastapi import HTTPException, status

from sqlalchemy.orm import Session
from app.models.house import House, HouseCreate
from fastapi import HTTPException, status

def get_house(db: Session, house_id: int):
    """
    Retrieve a house by its ID.
    
    :param db: Database session
    :param house_id: ID of the house to retrieve
    :return: The retrieved house object
    """
    house = db.query(House).filter(House.house_id == house_id).first()
    if not house:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="House not found")
    return house

def get_houses(db: Session, skip: int = 0, limit: int = 10):
    """
    Retrieve a list of houses with pagination.
    
    :param db: Database session
    :param skip: Number of houses to skip
    :param limit: Maximum number of houses to retrieve
    :return: List of houses
    """
    return db.query(House).offset(skip).limit(limit).all()

def get_houses_by_owner(db: Session, owner_id: int):
    """
    Retrieve all houses owned by a specific owner.
    
    :param db: Database session
    :param owner_id: ID of the owner
    :return: List of houses owned by the owner
    """
    return db.query(House).filter(House.owner_id == owner_id).all()

def create_house(db: Session, house: HouseCreate):
    """
    Create a new house in the database.
    
    :param db: Database session
    :param house: HouseCreate object containing house details
    :return: The created house object
    """
    db_house = House(**house.dict())
    db.add(db_house)
    db.commit()
    db.refresh(db_house)
    return db_house

def update_house(db: Session, house_id: int, house: HouseCreate):
    """
    Update an existing house in the database.
    
    :param db: Database session
    :param house_id: ID of the house to update
    :param house: HouseCreate object containing updated house details
    :return: The updated house object
    """
    db_house = get_house(db, house_id)
    for key, value in house.dict().items():
        setattr(db_house, key, value)
    db.commit()
    db.refresh(db_house)
    return db_house

def delete_house(db: Session, house_id: int):
    """
    Delete a house from the database.
    
    :param db: Database session
    :param house_id: ID of the house to delete
    :return: The deleted house object
    """
    db_house = get_house(db, house_id)
    db.delete(db_house)
    db.commit()
    return db_house

def get_house_by_id(db: Session, house_id: int):
    """
    Retrieve a house by its ID.
    
    :param db: Database session
    :param house_id: ID of the house to retrieve
    :return: The retrieved house object
    """
    return get_house(db, house_id)
