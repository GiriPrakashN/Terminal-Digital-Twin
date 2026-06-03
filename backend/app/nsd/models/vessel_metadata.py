from dataclasses import dataclass


@dataclass(slots=True)
class VesselMetadata:
    """
    Canonical vessel metadata model.

    Represents vessel-level information decoded
    from an NSD file.

    This model is independent of:
    - Database models
    - API schemas
    - UI models
    """

    vessel_name: str
    vessel_code: str

    total_bays: int = 0
    total_rows: int = 0
    total_tiers: int = 0
    total_hatches: int = 0

    vessel_length: float = 0.0
    vessel_beam: float = 0.0
    vessel_depth: float = 0.0

    nsd_version: str = ""