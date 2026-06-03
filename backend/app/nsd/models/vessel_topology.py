from dataclasses import dataclass, field

from app.nsd.models.vessel_metadata import (
    VesselMetadata,
)
from app.nsd.models.vessel_hatch import (
    VesselHatch,
)
from app.nsd.models.vessel_bay import (
    VesselBay,
)
from app.nsd.models.vessel_row import (
    VesselRow,
)
from app.nsd.models.vessel_tier import (
    VesselTier,
)
from app.nsd.models.vessel_slot import (
    VesselSlot,
)
from app.nsd.models.vessel_geometry import (
    VesselGeometry,
)


@dataclass(slots=True)
class VesselTopology:
    """
    Canonical vessel topology aggregate.

    This is the primary object returned
    by the NSD decoder.

    Everything downstream should consume
    this object instead of raw NSD data.
    """

    metadata: VesselMetadata

    geometry: VesselGeometry

    hatches: list[VesselHatch] = field(
        default_factory=list
    )

    bays: list[VesselBay] = field(
        default_factory=list
    )

    rows: list[VesselRow] = field(
        default_factory=list
    )

    tiers: list[VesselTier] = field(
        default_factory=list
    )

    slots: list[VesselSlot] = field(
        default_factory=list
    )