from dataclasses import dataclass


@dataclass(slots=True)
class STKARecord:
    """
    Raw STKA record.

    Represents one decoded STKA
    structure before topology
    mapping is understood.
    """

    field_1: int
    field_2: int
    field_3: int
    field_4: int
    field_5: int
    field_6: int
    field_7: int
    field_8: int