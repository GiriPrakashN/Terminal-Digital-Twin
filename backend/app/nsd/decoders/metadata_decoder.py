import re

from app.nsd.models.vessel_metadata import (
    VesselMetadata,
)


class MetadataDecoder:
    """
    Decodes vessel metadata
    from NSD binary content.
    """

    def decode(
        self,
        data: bytes,
    ) -> VesselMetadata:
        """
        Extract vessel metadata.

        Current implementation:
        - Vessel name
        - Vessel code

        Future implementation:
        - NSD version
        - Vessel dimensions
        - Hatch count
        - Bay count
        """

        decoded_text = data.decode(
            "latin1",
            errors="ignore",
        )

        vessel_name = "UNKNOWN"

        matches = re.findall(
            r"MSC\s+[A-Z0-9 ]+",
            decoded_text,
        )

        if matches:

            vessel_name = max(
                matches,
                key=len,
            ).strip()

        vessel_code = "UNKNOWN"

        if vessel_name != "UNKNOWN":

            vessel_code = (
                vessel_name.split()[0]
            )

        return VesselMetadata(
            vessel_name=vessel_name,
            vessel_code=vessel_code,
        )