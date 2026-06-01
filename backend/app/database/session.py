from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import sessionmaker

from app.core.config import settings
from app.core.logging_config import logger


logger.info(
    "Initializing PostgreSQL database engine",
    host=settings.POSTGRES_HOST,
    port=settings.POSTGRES_PORT,
    database=settings.POSTGRES_DB,
)


engine = create_engine(
    settings.database_url,
    echo=settings.DATABASE_ECHO,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20,
    future=True,
)


SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    """
    Base declarative model for SQLAlchemy ORM.
    """

    pass


def get_db():
    """
    Database session dependency.
    """

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()