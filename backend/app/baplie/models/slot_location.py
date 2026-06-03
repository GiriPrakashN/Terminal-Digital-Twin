from dataclasses import dataclass


@dataclass(slots=True)
class SlotLocation:
    """
    Canonical BAPLIE slot location.

    Example:

        010282

        bay  = 01
        row  = 02
        tier = 82
    """

    location: str

    bay: int

    row: int

    tier: int