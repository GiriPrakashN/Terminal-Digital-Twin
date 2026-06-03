from app.baplie.models.slot_location import (
    SlotLocation,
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

from app.nsd.models.vessel_topology import (
    VesselTopology,
)


class TopologyReconstructor:
    """
    Build VesselTopology from
    discovered slot locations.

    Version 1:
    - Bays
    - Rows
    - Tiers
    - Slots

    derived from BAPLIE.
    """

    def reconstruct(
        self,
        topology: VesselTopology,
        slot_locations: list[SlotLocation],
    ) -> VesselTopology:

        bay_numbers = sorted(
            {
                slot.bay
                for slot in slot_locations
            }
        )

        row_numbers = sorted(
            {
                slot.row
                for slot in slot_locations
            }
        )

        tier_numbers = sorted(
            {
                slot.tier
                for slot in slot_locations
            }
        )

        # ----------------------------------
        # Bays
        # ----------------------------------

        topology.bays = [
            VesselBay(
                bay_number=bay,
                bay_label=f"{bay:03}",
                max_rows=len(
                    row_numbers
                ),
                max_tiers=len(
                    tier_numbers
                ),
            )
            for bay in bay_numbers
        ]

        # ----------------------------------
        # Rows
        # ----------------------------------

        rows = []

        for bay in bay_numbers:

            for row in row_numbers:

                if row == 0:
                    side = "CENTER"

                elif row % 2 == 0:
                    side = "PORT"

                else:
                    side = "STARBOARD"

                rows.append(
                    VesselRow(
                        bay_number=bay,
                        row_number=row,
                        row_label=f"{row:02}",
                        side=side,
                    )
                )

        topology.rows = rows

        # ----------------------------------
        # Tiers
        # ----------------------------------

        tiers = []

        for bay in bay_numbers:

            for tier in tier_numbers:

                is_above_deck = (
                    tier >= 80
                )

                tiers.append(
                    VesselTier(
                        bay_number=bay,
                        tier_number=tier,
                        tier_label=f"{tier:02}",
                        tier_level_type=(
                            "ABOVE_DECK"
                            if is_above_deck
                            else "BELOW_DECK"
                        ),
                        is_above_deck=(
                            is_above_deck
                        ),
                    )
                )

        topology.tiers = tiers

        # ----------------------------------
        # Slots
        # ----------------------------------

        slots = []

        bay_spacing = (
            topology.geometry.bay_spacing_x
        )

        row_spacing = (
            topology.geometry.row_spacing_y
        )

        tier_spacing = (
            topology.geometry.tier_spacing_z
        )

        for slot in slot_locations:

            row_side = (
                "CENTER"
                if slot.row == 0
                else (
                    "PORT"
                    if slot.row % 2 == 0
                    else "STARBOARD"
                )
            )

            tier_level_type = (
                "ABOVE_DECK"
                if slot.tier >= 80
                else "BELOW_DECK"
            )

            slots.append(
                VesselSlot(
                    slot_code=slot.location,
                    bay_number=slot.bay,
                    row_number=slot.row,
                    tier_number=slot.tier,
                    row_side=row_side,
                    tier_level_type=(
                        tier_level_type
                    ),
                    x_position=(
                        slot.bay
                        * bay_spacing
                    ),
                    y_position=(
                        slot.row
                        * row_spacing
                    ),
                    z_position=(
                        slot.tier
                        * tier_spacing
                    ),
                )
            )

        topology.slots = slots

        return topology