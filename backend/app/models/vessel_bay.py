from sqlalchemy import Boolean
from sqlalchemy import Float
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class VesselBay(BaseModel):
    """
    Vessel bay topology entity.
    """

    __tablename__ = "vessel_bays"

    __table_args__ = {
        "schema": "core",
    }

    vessel_id: Mapped[str] = mapped_column(
        ForeignKey("core.vessels.id"),
        nullable=False,
        index=True,
    )

    bay_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        index=True,
    )

    bay_label: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
    )

    deck_type: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    max_rows: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    max_tiers: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    longitudinal_position_m: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    hatch_cover_reference: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    is_active_bay: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    vessel = relationship(
        "Vessel",
        backref="bays",
    )