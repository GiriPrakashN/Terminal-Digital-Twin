from app.nsd.nsd_binary_reader import (
    NSDBinaryReader,
)
from app.nsd.nsd_block_locator import (
    NSDBlockLocator,
)
from app.nsd.nsd_block_extractor import (
    NSDBlockExtractor,
)

from app.nsd.decoders.metadata_decoder import (
    MetadataDecoder,
)

from app.nsd.decoders.geometry_decoder import (
    GeometryDecoder,
)

from app.nsd.models.vessel_topology import (
    VesselTopology,
)


class NSDDecoder:
    """
    Canonical NSD decoder.

    All NSD decoding should flow
    through this class.

    Output:
        VesselTopology
    """

    def __init__(self) -> None:

        self.binary_reader = (
            NSDBinaryReader()
        )

        self.block_locator = (
            NSDBlockLocator()
        )

        self.block_extractor = (
            NSDBlockExtractor()
        )

        self.metadata_decoder = (
            MetadataDecoder()
        )

        self.geometry_decoder = (
            GeometryDecoder()
        )

    def decode(
        self,
        file_path: str,
    ) -> VesselTopology:
        """
        Decode NSD file into
        VesselTopology.
        """

        data = self.binary_reader.read(
            file_path
        )

        metadata = (
            self.metadata_decoder.decode(
                data
            )
        )

        geometry = (
            self.geometry_decoder.decode(
                data
            )
        )

        topology = VesselTopology(
            metadata=metadata,
            geometry=geometry,
        )

        return topology