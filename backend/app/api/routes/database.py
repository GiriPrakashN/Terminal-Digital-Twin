from fastapi import APIRouter
from sqlalchemy import text

from app.core.logging_config import logger
from app.database.session import SessionLocal


router = APIRouter()


@router.get("/database/health")
async def database_health_check():
    """
    Validate PostgreSQL connectivity.
    """

    logger.info("Database health check initiated")

    db = SessionLocal()

    try:
        result = db.execute(text("SELECT 1"))

        value = result.scalar()

        logger.info(
            "Database connectivity successful",
            result=value,
        )

        return {
            "database_status": "connected",
            "validation_result": value,
        }

    except Exception as error:
        logger.error(
            "Database connectivity failed",
            error=str(error),
        )

        return {
            "database_status": "failed",
            "error": str(error),
        }

    finally:
        db.close()
        

from app.core.config import settings


@router.get("/database/debug")
async def database_debug():
    """
    Debug database configuration.
    """

    return {
        "host": settings.POSTGRES_HOST,
        "port": settings.POSTGRES_PORT,
        "database": settings.POSTGRES_DB,
        "user": settings.POSTGRES_USER,
        "database_url": settings.database_url.replace(
            settings.POSTGRES_PASSWORD,
            "******",
        ),
    }