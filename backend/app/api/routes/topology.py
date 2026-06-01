from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.session import SessionLocal

from app.database.session import get_db

from app.geometry.vessel_coordinate_generator import (
    VesselCoordinateGenerator,
)

from app.models.vessel_row import VesselRow

from app.models.vessel_bay import VesselBay

from app.services.vessel_topology_service import (
    VesselTopologyService,
)


router = APIRouter()


# =========================================================
# TOPOLOGY PREVIEW
# =========================================================

@router.get(
    "/preview/{vessel_code}",
)
def generate_topology_preview(
    vessel_code: str,
    db: Session = Depends(get_db),
):
    """
    Generate vessel topology preview.
    """

    topology_service = (
        VesselTopologyService(db)
    )

    topology_preview = (
        topology_service
        .generate_complete_topology_preview(
            vessel_code,
        )
    )

    return topology_preview


# =========================================================
# RUNTIME VESSEL GEOMETRY
# =========================================================

@router.get(
    "/vessel/{vessel_id}/geometry",
)
async def get_vessel_geometry(
    vessel_id: str,
):
    """
    Get render-ready vessel geometry.

    Generates:
    - slot lattice
    - bay topology
    - tier elevations
    - runtime vessel metadata
    """

    db = SessionLocal()

    try:

        coordinate_generator = (
            VesselCoordinateGenerator()
        )

        # =================================================
        # FETCH VESSEL ROWS
        # =================================================

        vessel_rows = (
            db.query(
                VesselRow,
                VesselBay,
            )
            .join(
                VesselBay,
                VesselRow.vessel_bay_id
                == VesselBay.id,
            )
            .filter(
                VesselBay.vessel_id
                == vessel_id
            )
            .all()
        )

        # =================================================
        # SLOT GEOMETRY PAYLOAD
        # =================================================

        geometry_payload = []

        # =================================================
        # STANDARD CONTAINER VESSEL TIERS
        # =================================================

        tiers = [

            # -----------------------------
            # UNDER DECK
            # -----------------------------

            2,
            4,
            6,
            8,

            # -----------------------------
            # ABOVE DECK
            # -----------------------------

            82,
            84,
            86,
            88,
        ]

        # =================================================
        # GENERATE SLOT COORDINATES
        # =================================================

        for (
            vessel_row,
            vessel_bay,
        ) in vessel_rows:

            for tier in tiers:

                coordinates = (
                    coordinate_generator
                    .generate_slot_coordinates(

                        bay_number=(
                            vessel_bay.bay_number
                        ),

                        row_number=(
                            vessel_row.row_number
                        ),

                        row_side=(
                            vessel_row.row_side
                        ),

                        tier_number=tier,
                    )
                )

                geometry_payload.append(
                    {

                        "bay_number":
                            vessel_bay.bay_number,

                        "row_number":
                            vessel_row.row_number,

                        "row_label":
                            vessel_row.row_label,

                        "row_side":
                            vessel_row.row_side,

                        "tier_number":
                            tier,

                        "coordinates":
                            coordinates,
                    }
                )

        # =================================================
        # RUNTIME BAY STRUCTURE
        # =================================================

        runtime_bays = []

        processed_bays = set()

        for (
            vessel_row,
            vessel_bay,
        ) in vessel_rows:

            if (
                vessel_bay.bay_number
                not in processed_bays
            ):

                bay_x_position = (
                    (
                        vessel_bay.bay_number
                        - 1
                    )
                    * 6.0
                )

                runtime_bays.append(
                    {

                        "bay_number":
                            vessel_bay.bay_number,

                        "x":
                            round(
                                bay_x_position,
                                2,
                            ),

                        "width":
                            6.0,

                        "is_20ft_bay":
                            (
                                vessel_bay.bay_number
                                % 2
                            ) == 0,
                    }
                )

                processed_bays.add(
                    vessel_bay.bay_number
                )

        # =================================================
        # SORT BAYS
        # =================================================

        runtime_bays = sorted(
            runtime_bays,
            key=lambda bay:
                bay["bay_number"],
        )

        # =================================================
        # FINAL RESPONSE
        # =================================================

        return {

            # ---------------------------------------------
            # VESSEL
            # ---------------------------------------------

            "vessel_id":
                vessel_id,

            "vessel_name":
                "MSC DHANTIA",

            # ---------------------------------------------
            # DIMENSIONS
            # ---------------------------------------------

            "vessel_length":
                366,

            "vessel_beam":
                48,

            "bridge_position":
                110,

            # ---------------------------------------------
            # TOPOLOGY
            # ---------------------------------------------

            "geometry_count":
                len(
                    geometry_payload
                ),

            "runtime_bays":
                runtime_bays,

            "geometry":
                geometry_payload,
        }

    finally:

        db.close()