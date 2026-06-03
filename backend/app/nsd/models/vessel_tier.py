from dataclasses import dataclass


@dataclass(slots=True)
class VesselTier:
    """
    Canonical vessel tier model.

    Represents a vertical tier
    within a vessel bay.
    """

    bay_number: int

    tier_number: int

    tier_label: str

    tier_level_type: str

    is_above_deck: bool

    is_active: bool = True