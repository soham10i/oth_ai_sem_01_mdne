from fastapi import APIRouter
from app.controllers import street_controller

router = APIRouter()

router.include_router(street_controller.router, prefix="", tags=["streets"])