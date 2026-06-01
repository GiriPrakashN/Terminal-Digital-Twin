from sqlalchemy import Boolean
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class VesselRow(BaseModel):
    """
    Vessel row topology entity.
    """

    __tablename__ = "vessel_rows"

    __table_args__ = {
        "schema": "core",
    }

    vessel_bay_id: Mapped[str] = mapped_column(
        ForeignKey("core.vessel_bays.id"),
        nullable=False,
        index=True,
    )

    row_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        index=True,
    )

    row_label: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
    )

    row_side: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    is_center_row: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    max_tiers: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    vessel_bay = relationship(
        "VesselBay",
        backref="rows",
    )