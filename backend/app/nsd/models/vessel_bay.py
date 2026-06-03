from dataclasses import dataclass


@dataclass(slots=True)
class VesselBay:
    """
    Canonical vessel bay model.

    Represents a bay decoded
    from the NSD file.
    """

    bay_number: int

    bay_label: str

    hatch_number: int = 0

    deck_type: str = "MIXED"

    max_rows: int = 0
    max_tiers: int = 0

    is_active: bool = True