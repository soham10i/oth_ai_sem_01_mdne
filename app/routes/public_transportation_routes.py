from fastapi import APIRouter
from app.controllers import public_transportation_controller

router = APIRouter()

router.include_router(public_transportation_controller.router, prefix="", tags=["public_transportation"])