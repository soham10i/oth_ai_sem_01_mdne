from fastapi import APIRouter
from app.controllers import waste_management_controller

router = APIRouter()

router.include_router(waste_management_controller.router, prefix="", tags=["waste_management"])