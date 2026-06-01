from sqlalchemy.orm import Session

from app.core.logging_config import logger
from app.models.vessel import Vessel
from app.repositories.vessel_repository import VesselRepository
from app.topology.vessel_topology_generator import (
    VesselTopologyGenerator,
)
from app.geometry.vessel_geometry_calculator import (
    VesselGeometryCalculator,
)
from app.models import vessel

class VesselTopologyService:
    """
    Enterprise vessel topology orchestration service.
    """

    def __init__(
        self,
        db_session: Session,
    ) -> None:
        self.db_session = db_session

        self.vessel_repository = VesselRepository(
            db_session,
        )
        self.topology_generator = (VesselTopologyGenerator()
        )
        
        self.geometry_calculator = (
            VesselGeometryCalculator()
        )

    def validate_vessel_exists(
        self,
        vessel_code: str,
    ) -> Vessel:
        """
        Validate vessel existence.
        """

        logger.info(
            "Validating vessel existence",
            vessel_code=vessel_code,
        )

        vessel = self.vessel_repository.get_by_vessel_code(
            vessel_code,
        )

        if not vessel:
            logger.error(
                "Vessel not found",
                vessel_code=vessel_code,
            )

            raise ValueError(
                f"Vessel with code '{vessel_code}' not found."
            )

        logger.info(
            "Vessel validation successful",
            vessel_id=vessel.id,
            vessel_code=vessel.vessel_code,
        )

        return vessel
      
    def generate_complete_topology_preview(
        self,
        vessel_code: str,
    ) -> dict:
        """
        Generate complete vessel topology preview.
        """

        vessel = self.validate_vessel_exists(
            vessel_code,
        )

        logger.info(
            "Generating complete vessel topology preview",
            vessel_code=vessel_code,
        )

        generated_bays = (
            self.topology_generator.generate_bay_configuration(
                vessel.total_bays,
            )
        )

        generated_rows = (
            self.topology_generator.generate_row_configuration(
                max_rows=21,
            )
        )

        generated_tiers = (
            self.topology_generator.generate_tier_configuration(
                max_hold_tiers=5,
                max_deck_tiers=5,
            )
        )

        generated_slots = (
            self.topology_generator.generate_slot_configuration(
                 bay_number=1,
                row_configurations=generated_rows,
                tier_configurations=generated_tiers,
            )
        )

        sample_slots = []

        for slot in generated_slots:

            spatial_coordinates = (
                self.geometry_calculator.calculate_slot_coordinates(
                bay_number=slot["bay_number"],
                row_number=slot["row_number"],
                tier_number=slot["tier_number"],
            )
            )

        enriched_slot = {
                 **slot,
                **spatial_coordinates,
        }

        sample_slots.append(
            enriched_slot,
        )

        logger.info(
            "Completed topology preview generation",
            generated_bays=len(generated_bays),
            generated_rows=len(generated_rows),
            generated_tiers=len(generated_tiers),
            generated_slots=len(sample_slots),
        )  