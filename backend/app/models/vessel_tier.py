from sqlalchemy import Boolean
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class VesselTier(BaseModel):
    """
    Vessel tier topology entity.
    """

    __tablename__ = "vessel_tiers"

    __table_args__ = {
        "schema": "core",
    }

    vessel_row_id: Mapped[str] = mapped_column(
        ForeignKey("core.vessel_rows.id"),
        nullable=False,
        index=True,
    )

    tier_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        index=True,
    )

    tier_label: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
    )

    tier_level_type: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    is_above_deck: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    stack_weight_limit_kg: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    vessel_row = relationship(
        "VesselRow",
        backref="tiers",
    )