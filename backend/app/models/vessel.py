from sqlalchemy import Float
from sqlalchemy import Integer
from sqlalchemy import JSON
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.models.base import BaseModel


class Vessel(BaseModel):
    """
    Master vessel entity for digital twin operations.
    """

    __tablename__ = "vessels"

    __table_args__ = {
        "schema": "core",
    }

    vessel_code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
        index=True,
    )

    vessel_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    imo_number: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )

    call_sign: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )

    vessel_type: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    operator_name: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    length_overall_m: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    beam_m: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    max_draft_m: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    total_bays: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    total_rows: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    total_tiers: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    nsd_version: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    metadata_json: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True,
    )