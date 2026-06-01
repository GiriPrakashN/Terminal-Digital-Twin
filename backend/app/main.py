from contextlib import asynccontextmanager

from fastapi import FastAPI

from fastapi.responses import ORJSONResponse

from fastapi.middleware.cors import CORSMiddleware

from app.api.api_router import api_router

from app.core.config import settings

from app.core.logging_config import logger

from app.core.logging_config import setup_logging


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application startup/shutdown lifecycle.
    """

    setup_logging()

    logger.info(
        "Starting Terminal Digital Twin Platform",
        app_name=settings.APP_NAME,
        environment=settings.APP_ENV,
    )

    yield

    logger.info(
        "Shutting down application",
    )


app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    lifespan=lifespan,
    default_response_class=ORJSONResponse,
)

# =========================================================
# CORS MIDDLEWARE
# =========================================================

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)

# =========================================================
# API ROUTER REGISTRATION
# =========================================================

app.include_router(
    api_router,
    prefix=settings.API_V1_PREFIX,
)