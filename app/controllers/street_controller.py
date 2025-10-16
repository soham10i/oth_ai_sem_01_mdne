from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.models.street import StreetCreate, StreetResponse
from app.services import street_service
from app.database.connection import get_db
from app.services.auth_service import get_current_user
from app.models.user import User

router = APIRouter()

def check_admin_user(current_user: User):
    if current_user.user_type != 'admin':
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail="Only admin can perform this action")

@router.post("/add", response_model=StreetResponse, status_code=status.HTTP_201_CREATED)
def add_street(street: StreetCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    return street_service.create_street(db=db, street=street)

@router.get("/fetchAll", response_model=List[StreetResponse])
def fetch_all_streets(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    streets = street_service.get_streets(db, skip=skip, limit=limit)
    return streets

@router.get("/fetch/{street_id}", response_model=StreetResponse)
def fetch_street(street_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    db_street = street_service.get_street(db, street_id=street_id)
    if db_street is None:
        raise HTTPException(status_code=404, detail="Street not found")
    return db_street

@router.put("/update/{street_id}", response_model=StreetResponse)
def update_street_details(street_id: int, street: StreetCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    db_street = street_service.update_street(db, street_id=street_id, street=street)
    if db_street is None:
        raise HTTPException(status_code=404, detail="Street not found")
    return db_street

@router.delete("/delete/{street_id}", response_model=StreetResponse)
def delete_street_details(street_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    db_street = street_service.delete_street(db, street_id=street_id)
    if db_street is None:
        raise HTTPException(status_code=404, detail="Street not found")
    return db_street