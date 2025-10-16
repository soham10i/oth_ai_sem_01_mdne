from pydantic import BaseModel
from typing import Optional

class TrashBinBase(BaseModel):
    location: str
    capacity: float
    fill_level: float
    status: str

class TrashBinCreate(TrashBinBase):
    pass

class TrashBinUpdate(BaseModel):
    location: Optional[str] = None
    capacity: Optional[float] = None
    fill_level: Optional[float] = None
    status: Optional[str] = None

class TrashBin(TrashBinBase):
    id: int

    class Config:
        from_attributes = True

class TrashBinResponse(BaseModel):
    id: int
    location: str
    capacity: float
    fill_level: float
    status: str