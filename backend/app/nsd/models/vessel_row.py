from dataclasses import dataclass


@dataclass(slots=True)
class VesselRow:
    """
    Canonical vessel row model.

    Represents a row within a bay.
    """

    bay_number: int

    row_number: int

    row_label: str

    side: str

    is_active: bool = True