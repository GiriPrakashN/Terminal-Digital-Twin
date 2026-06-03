from app.nsd.models.vessel_topology import (
    VesselTopology,
)


class TopologyExporter:
    """
    Export VesselTopology into
    frontend-consumable JSON.
    """

    def export(
        self,
        topology: VesselTopology,
    ) -> dict:

        return {
            "metadata": {
                "vessel_name": (
                    topology.metadata.vessel_name
                ),
                "vessel_code": (
                    topology.metadata.vessel_code
                ),
            },
            "geometry": {
                "vessel_length": (
                    topology.geometry.vessel_length
                ),
                "vessel_beam": (
                    topology.geometry.vessel_beam
                ),
                "bay_spacing_x": (
                    topology.geometry.bay_spacing_x
                ),
                "row_spacing_y": (
                    topology.geometry.row_spacing_y
                ),
                "tier_spacing_z": (
                    topology.geometry.tier_spacing_z
                ),
            },
            "bays": [
                {
                    "bay_number": bay.bay_number,
                    "bay_label": bay.bay_label,
                    "max_rows": bay.max_rows,
                    "max_tiers": bay.max_tiers,
                }
                for bay in topology.bays
            ],
            "slots": [
                {
                    "slot_code": slot.slot_code,
                    "bay_number": slot.bay_number,
                    "row_number": slot.row_number,
                    "tier_number": slot.tier_number,
                    "x": slot.x_position,
                    "y": slot.y_position,
                    "z": slot.z_position,
                    "row_side": slot.row_side,
                    "tier_level_type": (
                        slot.tier_level_type
                    ),
                }
                for slot in topology.slots
            ],
        }