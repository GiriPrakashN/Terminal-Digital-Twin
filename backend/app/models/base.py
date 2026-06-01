from datetime import datetime
from uuid import uuid4

from sqlalchemy import Boolean
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.database.session import Base


class TimestampMixin:
    """
    Common timestamp tracking columns.
    """

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
    )


class AuditMixin:
    """
    Common audit tracking columns.
    """

    created_by: Mapped[str] = mapped_column(
        String(100),
        default="system",
        nullable=False,
    )

    updated_by: Mapped[str] = mapped_column(
        String(100),
        default="system",
        nullable=False,
    )


class SoftDeleteMixin:
    """
    Soft delete and active status tracking.
    """

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    is_deleted: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )


class VersionMixin:
    """
    Optimistic locking/version tracking.
    """

    version: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False,
    )


class BaseModel(
    Base,
    TimestampMixin,
    AuditMixin,
    SoftDeleteMixin,
    VersionMixin,
):
    """
    Enterprise reusable base ORM model.
    """

    __abstract__ = True

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )