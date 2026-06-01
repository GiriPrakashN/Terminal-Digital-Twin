from app.core.logging_config import logger


class VesselCoordinateGenerator:
    """
    Enterprise vessel coordinate generation engine.

    Generates:
    - Bay coordinates
    - Row coordinates
    - Tier elevations
    - Slot world positions
    """

    # =========================================
    # VESSEL SPATIAL CONSTANTS
    # =========================================

    BAY_SPACING = 6.0

    ROW_SPACING = 2.5

    TIER_HEIGHT = 2.6

    DECK_TIER_START = 80

    HOLD_TIER_START = 2

    DECK_ELEVATION = 24

    def generate_slot_coordinates(
        self,
        bay_number: int,
        row_number: int,
        row_side: str,
        tier_number: int,
    ) -> dict:
        """
        Generate render-ready slot coordinates.
        """

        logger.info(
            "Generating vessel slot coordinates",
            bay_number=bay_number,
            row_number=row_number,
            row_side=row_side,
            tier_number=tier_number,
        )

        # =====================================
        # LONGITUDINAL POSITION
        # =====================================

        x_position = (
            (
                bay_number - 1
            )
            * self.BAY_SPACING
        )

        # =====================================
        # PORT / STARBOARD POSITION
        # =====================================

        if row_side == "PORT":

            y_position = (
                -1
                * row_number
                * self.ROW_SPACING
            )

        elif row_side == "STARBOARD":

            y_position = (
                row_number
                * self.ROW_SPACING
            )

        else:

            y_position = 0

        # =====================================
        # TIER ELEVATION
        # =====================================

        if tier_number >= 80:

            z_position = (
                self.DECK_ELEVATION
                + (
                    (
                        tier_number
                        - self.DECK_TIER_START
                    )
                    / 2
                )
                * self.TIER_HEIGHT
            )

        else:

            z_position = (
                (
                    tier_number
                    - self.HOLD_TIER_START
                )
                / 2
            ) * self.TIER_HEIGHT

        coordinate_result = {

            "x": round(
                x_position,
                2,
            ),

            "y": round(
                y_position,
                2,
            ),

            "z": round(
                z_position,
                2,
            ),

            "tier": tier_number,
        }

        logger.info(
            "Generated slot coordinates",
            coordinates=coordinate_result,
        )

        return coordinate_result