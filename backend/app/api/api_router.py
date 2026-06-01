from fastapi import APIRouter

from app.api.routes import database
from app.api.routes import health
from app.api.routes import topology
from app.api.routes import nsd

api_router = APIRouter()

api_router.include_router(
    health.router,
    tags=["Health"],
)

api_router.include_router(
    database.router,
    prefix="/database",
    tags=["Database"],
)

api_router.include_router(
    topology.router,
    prefix="/topology",
    tags=["Topology"],
)

api_router.include_router(
    nsd.router,
    prefix="/nsd",
    tags=["NSD"],
)