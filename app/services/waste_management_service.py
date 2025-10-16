from sqlalchemy.orm import Session
from app.models.waste_management import TrashBinCreate
from app.database.models import TrashBin

def create_trash_bin(db: Session, trash_bin: TrashBinCreate):
    db_trash_bin = TrashBin(**trash_bin.dict())
    db.add(db_trash_bin)
    db.commit()
    db.refresh(db_trash_bin)
    return db_trash_bin

def get_trash_bin(db: Session, trash_bin_id: int):
    return db.query(TrashBin).filter(TrashBin.id == trash_bin_id).first()

def get_trash_bins(db: Session, skip: int = 0, limit: int = 100):
    return db.query(TrashBin).offset(skip).limit(limit).all()

def update_trash_bin(db: Session, trash_bin_id: int, trash_bin: TrashBinCreate):
    db_trash_bin = db.query(TrashBin).filter(TrashBin.id == trash_bin_id).first()
    if db_trash_bin:
        for key, value in trash_bin.dict().items():
            setattr(db_trash_bin, key, value)
        db.commit()
        db.refresh(db_trash_bin)
    return db_trash_bin

def delete_trash_bin(db: Session, trash_bin_id: int):
    db_trash_bin = db.query(TrashBin).filter(TrashBin.id == trash_bin_id).first()
    if db_trash_bin:
        db.delete(db_trash_bin)
        db.commit()
    return db_trash_bin