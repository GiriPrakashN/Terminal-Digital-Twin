from dataclasses import dataclass


@dataclass(slots=True)
class VesselGeometry:
    """
    Canonical vessel geometry model.

    Represents vessel-wide geometry
    characteristics decoded from NSD.
    """

    bay_spacing_x: float = 6.0

    row_spacing_y: float = 2.5

    tier_spacing_z: float = 2.6

    vessel_length: float = 0.0

    vessel_beam: float = 0.0

    vessel_depth: float = 0.0

    deck_elevation: float = 25.0