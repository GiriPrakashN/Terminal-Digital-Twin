from app.core.logging_config import logger


class VesselGeometryCalculator:
    """
    Enterprise vessel spatial geometry calculator.
    """

    BAY_SPACING_X = 6.0
    ROW_SPACING_Y = 2.5
    TIER_SPACING_Z = 2.6

    def calculate_slot_coordinates(
        self,
        bay_number: int,
        row_number: int,
        tier_number: int,
    ) -> dict:
        """
        Calculate spatial coordinates for slot.
        """

        logger.info(
            "Calculating vessel slot coordinates",
            bay_number=bay_number,
            row_number=row_number,
            tier_number=tier_number,
        )

        # X-axis → vessel longitudinal direction
        x_position = (
            (bay_number - 1) / 2
        ) * self.BAY_SPACING_X

        # Y-axis → port/starboard width
        if row_number == 0:
            y_position = 0.0

        elif row_number % 2 != 0:
            y_position = (
                ((row_number + 1) / 2)
                * self.ROW_SPACING_Y
            ) * -1

        else:
            y_position = (
                (row_number / 2)
                * self.ROW_SPACING_Y
            )

        # Z-axis → vertical elevation
        if tier_number < 80:

            z_position = (
                tier_number / 2
            ) * self.TIER_SPACING_Z

        else:

            z_position = (
                ((tier_number - 80) / 2)
                * self.TIER_SPACING_Z
            ) + 25

        calculated_coordinates = {
            "x_position": round(x_position, 2),
            "y_position": round(y_position, 2),
            "z_position": round(z_position, 2),
        }

        logger.info(
            "Calculated vessel slot coordinates",
            slot_coordinates=calculated_coordinates,
        )

        return calculated_coordinates