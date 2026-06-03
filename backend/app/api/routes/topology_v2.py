from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.session import get_db

from app.models.vessel import Vessel
from app.models.vessel_bay import VesselBay
from app.models.vessel_row import VesselRow
from app.models.vessel_tier import VesselTier
from app.models.container_slot import (
    ContainerSlot,
)
from app.services.vessel_coordinate_service import (
    VesselCoordinateService,
)

router = APIRouter()


@router.get(
    "/vessel/{vessel_id}",
)
def get_vessel_topology(
    vessel_id: str,
    db: Session = Depends(
        get_db
    ),
):
    """
    Return persisted vessel topology.

    Source:
        PostgreSQL

    Output:
        Frontend-ready topology.
    """

    vessel = (
        db.query(
            Vessel
        )
        .filter(
            Vessel.id
            == vessel_id
        )
        .first()
    )

    if not vessel:

        return {
            "error":
            "Vessel not found"
        }

    bays = (
        db.query(
            VesselBay
        )
        .filter(
            VesselBay.vessel_id
            == vessel_id
        )
        .all()
    )

    bay_ids = [
        bay.id
        for bay in bays
    ]

    rows = (
        db.query(
            VesselRow
        )
        .filter(
            VesselRow.vessel_bay_id.in_(
                bay_ids
            )
        )
        .all()
    )

    row_ids = [
        row.id
        for row in rows
    ]

    tiers = (
        db.query(
            VesselTier
        )
        .filter(
            VesselTier.vessel_row_id.in_(
                row_ids
            )
        )
        .all()
    )

    tier_ids = [
        tier.id
        for tier in tiers
    ]
    
    coordinate_service = (
    VesselCoordinateService()
)
    
    slots = (
        db.query(
            ContainerSlot
        )
        .filter(
            ContainerSlot.vessel_tier_id.in_(
                tier_ids
            )
        )
        .all()
    )

    return {

        "vessel": {

            "id":
                vessel.id,

            "vessel_code":
                vessel.vessel_code,

            "vessel_name":
                vessel.vessel_name,

            "total_bays":
                vessel.total_bays,

            "total_rows":
                vessel.total_rows,

            "total_tiers":
                vessel.total_tiers,
        },

        "counts": {

            "bays":
                len(
                    bays
                ),

            "rows":
                len(
                    rows
                ),

            "tiers":
                len(
                    tiers
                ),

            "slots":
                len(
                    slots
                ),
        },

        "bays": [

            {

                "id":
                    bay.id,

                "bay_number":
                    bay.bay_number,

                "bay_label":
                    bay.bay_label,

                "max_rows":
                    bay.max_rows,

                "max_tiers":
                    bay.max_tiers,
            }

            for bay in bays
        ],

        "slots": [

    {

        "slot_code":
            slot.slot_code,

        "bay_number":
            slot.bay_number,

        "row_number":
            slot.row_number,

        "tier_number":
            slot.tier_number,

        "occupied":
            slot.is_occupied,

        "coordinates":
            coordinate_service.calculate(
                bay_number=slot.bay_number,
                row_number=slot.row_number,
                tier_number=slot.tier_number,
            ),
    }

    for slot in slots
],
    }