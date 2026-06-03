class NSDBlockExtractor:
    """
    Production-grade NSD block extractor.

    Responsible only for extracting
    binary content from a given offset.

    No decoding logic belongs here.
    """

    def extract(
        self,
        data: bytes,
        offset: int,
        length: int,
    ) -> bytes:
        """
        Extract fixed-length block.

        Args:
            data: Complete NSD binary data
            offset: Starting position
            length: Number of bytes to extract

        Returns:
            bytes
        """

        if offset < 0:
            raise ValueError(
                "Offset cannot be negative."
            )

        if length <= 0:
            raise ValueError(
                "Length must be greater than zero."
            )

        if offset >= len(data):
            raise ValueError(
                "Offset exceeds data size."
            )

        end_position = min(
            offset + length,
            len(data),
        )

        return data[
            offset:end_position
        ]

    def extract_after_marker(
        self,
        data: bytes,
        marker_offset: int,
        marker_length: int,
        block_length: int,
    ) -> bytes:
        """
        Extract bytes immediately after a marker.

        Example:
            STKA offset
                ↓
            Skip marker
                ↓
            Extract payload
        """

        payload_offset = (
            marker_offset
            + marker_length
        )

        return self.extract(
            data=data,
            offset=payload_offset,
            length=block_length,
        )
        