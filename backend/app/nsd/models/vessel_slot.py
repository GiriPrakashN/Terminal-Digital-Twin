from dataclasses import dataclass


@dataclass(slots=True)
class VesselSlot:
    """
    Canonical vessel slot model.

    Represents a physical container slot
    within the vessel topology.
    """

    slot_code: str

    bay_number: int
    row_number: int
    tier_number: int

    row_side: str

    tier_level_type: str

    x_position: float = 0.0
    y_position: float = 0.0
    z_position: float = 0.0

    is_active: bool = True