from dataclasses import dataclass


@dataclass(slots=True)
class VesselHatch:
    """
    Canonical hatch model.

    Represents a hatch section
    decoded from the NSD file.
    """

    hatch_number: int

    start_bay: int
    end_bay: int

    hatch_label: str = ""

    hatch_length: float = 0.0
    hatch_width: float = 0.0

    is_active: bool = True