from fastapi import APIRouter
from routes.personnel import router as personnel_router

router = APIRouter()
router.include_router(personnel_router, prefix="/api/v1")