from app.nsd.models.vessel_geometry import (
    VesselGeometry,
)
from app.nsd.nsd_block_locator import (
    NSDBlockLocator,
)
from app.nsd.nsd_block_extractor import (
    NSDBlockExtractor,
)


class GeometryDecoder:
    """
    Decodes vessel geometry from the PICT block.

    Version 1:
    - Extract drawing canvas dimensions
    - Store geometry metadata

    Future:
    - Decode bay positions
    - Decode hatch geometry
    - Decode vessel outline
    """

    def decode(
        self,
        data: bytes,
    ) -> VesselGeometry:

        locator = NSDBlockLocator()

        blocks = locator.locate_blocks(
            data
        )

        if "PICT" not in blocks:

            return VesselGeometry()

        pict_offset = blocks["PICT"][0]

        extractor = NSDBlockExtractor()

        block = extractor.extract_after_marker(
            data=data,
            marker_offset=pict_offset,
            marker_length=4,
            block_length=64,
        )

        canvas_width = 0.0
        canvas_height = 0.0

        if len(block) >= 8:

            canvas_width = int.from_bytes(
                block[2:4],
                byteorder="big",
            )

            canvas_height = int.from_bytes(
                block[4:6],
                byteorder="big",
            )

        return VesselGeometry(
            vessel_length=canvas_width,
            vessel_beam=canvas_height,
        )