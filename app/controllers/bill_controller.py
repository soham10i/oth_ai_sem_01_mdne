from fastapi import APIRouter, HTTPException, status, Depends, Query
from typing import List, Optional
from app.services.bill_service import BillService
from app.models.bill_info import Bill, BillSchema
from sqlalchemy.orm import Session
from app.database.connection import get_db

router = APIRouter()

@router.post("/calculate_and_insert_bills")
async def calculate_and_insert_bills_endpoint(service: BillService = Depends(BillService)):
    try:
        service.calculate_and_insert_bills()
        return {"message": "Bills calculated and inserted successfully"}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.get("/bills/{house_id}", response_model=List[BillSchema])
def get_bills_by_house_id(house_id: int, db: Session = Depends(get_db)):
    try:
        bills = db.query(Bill).filter(Bill.house_id == house_id).all()
        if not bills:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No bills found for the given house ID")
        return bills
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.get("/bills", response_model=List[BillSchema])
def get_bills(house_id: Optional[int] = Query(None), user_id: Optional[int] = Query(None), service: BillService = Depends(BillService)):
    try:
        bills = service.fetch_all_bills(house_id=house_id, user_id=user_id)
        if not bills:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No bills found for the given filters")
        return bills
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.post("/bills/schedule")
async def schedule_monthly_bills(service: BillService = Depends(BillService)):
    try:
        service.start_monthly_scheduler()
        return {"message": "Monthly bill generation scheduler started successfully"}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))