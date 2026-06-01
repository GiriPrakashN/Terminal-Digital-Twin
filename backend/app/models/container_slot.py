from sqlalchemy import Boolean
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class ContainerSlot(BaseModel):
    """
    Physical vessel container slot topology.
    """

    __tablename__ = "container_slots"

    __table_args__ = {
        "schema": "core",
    }

    vessel_tier_id: Mapped[str] = mapped_column(
        ForeignKey("core.vessel_tiers.id"),
        nullable=False,
        index=True,
    )

    slot_code: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        unique=True,
        index=True,
    )

    bay_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    row_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    tier_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    iso_position_code: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    is_occupied: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    is_blocked: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    max_weight_kg: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    allowed_container_iso_types: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    vessel_tier = relationship(
        "VesselTier",
        backref="container_slots",
    )