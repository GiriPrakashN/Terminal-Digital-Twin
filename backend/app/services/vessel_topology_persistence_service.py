from sqlalchemy.orm import Session

from app.models.vessel import Vessel

from app.models.vessel_bay import VesselBay

from app.models.vessel_row import VesselRow

from app.models.vessel_tier import VesselTier

from app.models.container_slot import (
    ContainerSlot,
)

from app.nsd.models.vessel_topology import (
    VesselTopology,
)


class VesselTopologyPersistenceService:
    """
    Persist VesselTopology into
    relational database tables.
    """

    def persist(
        self,
        db: Session,
        vessel: Vessel,
        topology: VesselTopology,
    ) -> dict:

        bay_lookup = {}

        row_lookup = {}

        tier_lookup = {}

        # =================================================
        # BAYS
        # =================================================

        for bay in topology.bays:

            vessel_bay = VesselBay(
                vessel_id=vessel.id,
                bay_number=bay.bay_number,
                bay_label=bay.bay_label,
                deck_type=bay.deck_type,
                max_rows=bay.max_rows,
                max_tiers=bay.max_tiers,
            )

            db.add(
                vessel_bay
            )

            db.flush()

            bay_lookup[
                bay.bay_number
            ] = vessel_bay

        # =================================================
        # ROWS
        # =================================================

        for row in topology.rows:

            vessel_bay = bay_lookup[
                row.bay_number
            ]

            vessel_row = VesselRow(
                vessel_bay_id=vessel_bay.id,
                row_number=row.row_number,
                row_label=row.row_label,
                row_side=row.side,
                is_center_row=(
                    row.row_number == 0
                ),
                max_tiers=7,
            )

            db.add(
                vessel_row
            )

            db.flush()

            row_lookup[
                (
                    row.bay_number,
                    row.row_number,
                )
            ] = vessel_row

        # =================================================
        # TIERS
        # =================================================

        for tier in topology.tiers:

            for row_number in range(
                0,
                9,
            ):

                key = (
                    tier.bay_number,
                    row_number,
                )

                if (
                    key
                    not in row_lookup
                ):
                    continue

                vessel_row = (
                    row_lookup[key]
                )

                vessel_tier = (
                    VesselTier(
                        vessel_row_id=(
                            vessel_row.id
                        ),
                        tier_number=(
                            tier.tier_number
                        ),
                        tier_label=(
                            tier.tier_label
                        ),
                        tier_level_type=(
                            tier.tier_level_type
                        ),
                        is_above_deck=(
                            tier.is_above_deck
                        ),
                    )
                )

                db.add(
                    vessel_tier
                )

                db.flush()

                tier_lookup[
                    (
                        tier.bay_number,
                        row_number,
                        tier.tier_number,
                    )
                ] = vessel_tier

        # =================================================
        # SLOTS
        # =================================================

        for slot in topology.slots:

            key = (
                slot.bay_number,
                slot.row_number,
                slot.tier_number,
            )

            vessel_tier = (
                tier_lookup.get(
                    key
                )
            )

            if not vessel_tier:
                continue

            container_slot = (
                ContainerSlot(
                    vessel_tier_id=(
                        vessel_tier.id
                    ),
                    slot_code=(
                        slot.slot_code
                    ),
                    bay_number=(
                        slot.bay_number
                    ),
                    row_number=(
                        slot.row_number
                    ),
                    tier_number=(
                        slot.tier_number
                    ),
                    iso_position_code=(
                        slot.slot_code
                    ),
                )
            )

            db.add(
                container_slot
            )

        db.commit()

        return {
            "bay_count": len(
                topology.bays
            ),
            "row_count": len(
                topology.rows
            ),
            "tier_count": len(
                topology.tiers
            ),
            "slot_count": len(
                topology.slots
            ),
        }