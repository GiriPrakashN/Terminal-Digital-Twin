class VesselCoordinateService:
    """
    Converts vessel topology coordinates
    into renderable 3D coordinates.
    """

    BAY_SPACING = 6.0
    ROW_SPACING = 2.5
    TIER_SPACING = 2.6

    def calculate(
        self,
        bay_number: int,
        row_number: int,
        tier_number: int,
    ) -> dict:

        x = (
            bay_number
            * self.BAY_SPACING
        )

        y = (
            row_number
            * self.ROW_SPACING
        )

        z = (
            tier_number
            * self.TIER_SPACING
        )

        return {
            "x": x,
            "y": y,
            "z": z,
        }