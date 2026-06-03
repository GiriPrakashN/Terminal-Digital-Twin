from dataclasses import dataclass


@dataclass(slots=True)
class STKARelationship:
    """
    Semantic relationship extracted
    from STKA records.

    This is an intermediate model
    between raw STKA records and
    VesselTopology.
    """

    source_id: int

    target_id: int

    relationship_type: str

    raw_record_index: int