from uuid import uuid4

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.logging_config import logger
from app.models.vessel import Vessel
from app.models.vessel_bay import VesselBay
from app.parsers.nsd_parser import NSDParser
from app.services.vessel_geometry_service import (
    VesselGeometryService,
)


class VesselCreationService:
    """
    Enterprise vessel creation orchestration service.
    """

    def create_vessel_from_nsd(
        self,
        db: Session,
        nsd_file_path: str,
    ) -> dict:
        """
        Create vessel topology from NSD.
        """

        logger.info(
            "Starting vessel creation from NSD",
            nsd_file_path=nsd_file_path,
        )

        parser = NSDParser()

        token_result = (
            parser.extract_readable_tokens(
                nsd_file_path,
            )
        )

        bay_result = (
            parser.decode_bay_structure(
                nsd_file_path,
            )
        )

        vessel_name = "UNKNOWN"

        for token in token_result["tokens"]:

            if (
                token.isalpha()
                and len(token) > 4
            ):

                vessel_name = token

                break

        existing_vessel = db.execute(
            select(Vessel).where(
                Vessel.vessel_code
                == vessel_name[:4]
            )
        ).scalar_one_or_none()

        if existing_vessel:

            logger.info(
                "Existing vessel detected",
                vessel_id=existing_vessel.id,
                vessel_code=existing_vessel.vessel_code,
            )

            vessel = existing_vessel

        else:

            vessel = Vessel(
                id=str(uuid4()),
                vessel_code=vessel_name[:4],
                vessel_name=vessel_name,
                total_bays=bay_result[
                    "total_bays"
                ],
                total_rows=21,
                total_tiers=10,
                created_by="system",
                updated_by="system",
            )

            db.add(
                vessel
            )

            db.flush()

            logger.info(
                "Created vessel entity",
                vessel_id=vessel.id,
                vessel_name=vessel.vessel_name,
            )

        # Persist vessel bays
        for bay in bay_result["bays"]:

            existing_bay = (
                db.query(VesselBay)
                .filter(
                    VesselBay.vessel_id
                    == vessel.id,
                    VesselBay.bay_number
                    == bay["bay_number"],
                )
                .first()
            )

            if existing_bay:
                continue

            vessel_bay = VesselBay(
                id=str(uuid4()),
                vessel_id=vessel.id,
                bay_number=bay[
                    "bay_number"
                ],
                bay_label=bay[
                    "bay_label"
                ],
                deck_type="MIXED",
                max_rows=21,
                max_tiers=10,
                created_by="system",
                updated_by="system",
            )

            db.add(
                vessel_bay
            )

        db.commit()

        # Generate vessel rows
        geometry_service = (
            VesselGeometryService()
        )

        row_generation_result = (
            geometry_service
            .generate_rows_for_vessel(
                db=db,
                vessel_id=vessel.id,
            )
        )

        logger.info(
            "Completed vessel persistence",
            vessel_id=vessel.id,
            persisted_bay_count=len(
                bay_result["bays"]
            ),
            generated_row_count=(
                row_generation_result[
                    "generated_row_count"
                ]
            ),
        )

        return {
            "vessel_id": vessel.id,
            "vessel_name": vessel.vessel_name,
            "persisted_bays": len(
                bay_result["bays"]
            ),
            "generated_rows": (
                row_generation_result[
                    "generated_row_count"
                ]
            ),
        }