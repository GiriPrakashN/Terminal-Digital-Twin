from fastapi import APIRouter

from app.core.config import settings
from app.core.logging_config import logger


router = APIRouter()


@router.get("/health")
async def health_check():
    """
    Health check endpoint.
    """

    logger.info("Health check endpoint invoked")

    return {
        "status": "healthy",
        "application": settings.APP_NAME,
        "environment": settings.APP_ENV,
    }