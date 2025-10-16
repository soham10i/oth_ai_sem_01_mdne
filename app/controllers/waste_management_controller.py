from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.models.waste_management import TrashBinCreate, TrashBinResponse
from app.services import waste_management_service
from app.database.connection import get_db
from app.services.auth_service import get_current_user
from app.models.user import User

router = APIRouter()

def check_admin_user(current_user: User):
    if current_user.user_type != 'admin':
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail="Only admin can perform this action")

@router.post("/add", response_model=TrashBinResponse, status_code=status.HTTP_201_CREATED)
def add_trash_bin(trash_bin: TrashBinCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    return waste_management_service.create_trash_bin(db=db, trash_bin=trash_bin)

@router.get("/fetchAll", response_model=List[TrashBinResponse])
def fetch_all_trash_bins(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    trash_bins = waste_management_service.get_trash_bins(db, skip=skip, limit=limit)
    return trash_bins

@router.get("/fetch/{trash_bin_id}", response_model=TrashBinResponse)
def fetch_trash_bin(trash_bin_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    db_trash_bin = waste_management_service.get_trash_bin(db, trash_bin_id=trash_bin_id)
    if db_trash_bin is None:
        raise HTTPException(status_code=404, detail="Trash bin not found")
    return db_trash_bin

@router.put("/update/{trash_bin_id}", response_model=TrashBinResponse)
def update_trash_bin_details(trash_bin_id: int, trash_bin: TrashBinCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    db_trash_bin = waste_management_service.update_trash_bin(db, trash_bin_id=trash_bin_id, trash_bin=trash_bin)
    if db_trash_bin is None:
        raise HTTPException(status_code=404, detail="Trash bin not found")
    return db_trash_bin

@router.delete("/delete/{trash_bin_id}", response_model=TrashBinResponse)
def delete_trash_bin_details(trash_bin_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    check_admin_user(current_user)
    db_trash_bin = waste_management_service.delete_trash_bin(db, trash_bin_id=trash_bin_id)
    if db_trash_bin is None:
        raise HTTPException(status_code=404, detail="Trash bin not found")
    return db_trash_bin