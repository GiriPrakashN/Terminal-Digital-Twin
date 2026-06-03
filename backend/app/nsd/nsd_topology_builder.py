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


class NSDTopologyBuilder:
    """
    Build a vessel topology
    directly from NSD metadata
    and geometry.

    Version 1:

    Generates a canonical vessel
    structure suitable for
    rendering.

    Future versions will use
    STKA / CSAD information.
    """

    DEFAULT_BAYS = [
        1, 2, 3,
        5, 6, 7,
        9, 10, 11,
        13, 14, 15,
        17, 18, 19,
        21, 22, 23,
        30,
    ]

    DEFAULT_ROWS = [
        0, 1, 2, 3, 4,
        5, 6, 7, 8,
    ]

    DEFAULT_TIERS = [
        2, 4, 6, 8,
        82, 84, 86,
    ]

    def build(
        self,
        topology: VesselTopology,
    ) -> VesselTopology:

        bays = []

        for bay in self.DEFAULT_BAYS:

            bays.append(
                VesselBay(
                    bay_number=bay,
                    bay_label=f"{bay:03}",
                    max_rows=len(
                        self.DEFAULT_ROWS
                    ),
                    max_tiers=len(
                        self.DEFAULT_TIERS
                    ),
                )
            )

        topology.bays = bays

        rows = []

        for bay in self.DEFAULT_BAYS:

            for row in self.DEFAULT_ROWS:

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

        tiers = []

        for bay in self.DEFAULT_BAYS:

            for tier in self.DEFAULT_TIERS:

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

        for bay in self.DEFAULT_BAYS:

            for row in self.DEFAULT_ROWS:

                for tier in self.DEFAULT_TIERS:

                    row_side = (
                        "CENTER"
                        if row == 0
                        else (
                            "PORT"
                            if row % 2 == 0
                            else "STARBOARD"
                        )
                    )

                    tier_type = (
                        "ABOVE_DECK"
                        if tier >= 80
                        else "BELOW_DECK"
                    )

                    slot_code = (
                        f"{bay:03}"
                        f"{row:02}"
                        f"{tier:02}"
                    )

                    slots.append(
                        VesselSlot(
                            slot_code=slot_code,
                            bay_number=bay,
                            row_number=row,
                            tier_number=tier,
                            row_side=row_side,
                            tier_level_type=tier_type,
                            x_position=(
                                bay
                                * bay_spacing
                            ),
                            y_position=(
                                row
                                * row_spacing
                            ),
                            z_position=(
                                tier
                                * tier_spacing
                            ),
                        )
                    )

        topology.slots = slots

        return topology