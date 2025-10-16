from pydantic import BaseModel
from typing import Optional

class StreetBase(BaseModel):
    name: str
    city: str
    postal_code: str

class StreetCreate(StreetBase):
    pass

class StreetUpdate(BaseModel):
    name: Optional[str] = None
    city: Optional[str] = None
    postal_code: Optional[str] = None

class Street(StreetBase):
    id: int

    class Config:
        from_attributes = True

class StreetResponse(BaseModel):
    id: int
    name: str
    city: str
    postal_code: str