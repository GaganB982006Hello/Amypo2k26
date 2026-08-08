"""
Health Check Router
GET /api/v1/health
"""
import time
from fastapi import APIRouter
from schemas import HealthResponse
from services.scoring import is_model_loaded

router = APIRouter()
START_TIME = time.time()


@router.get("/health", response_model=HealthResponse, tags=["System"])
async def health_check():
    """Returns system health status and model load state."""
    return HealthResponse(
        status="ok",
        model_loaded=is_model_loaded(),
        version="1.0.0",
        uptime_seconds=round(time.time() - START_TIME, 2)
    )
