import re

from app.nsd.nsd_block_extractor import (
    NSDBlockExtractor,
)


class NSDTextDecoder:
    """
    Decodes the TEXT block
    from an NSD file.
    """

    def __init__(self) -> None:

        self.block_extractor = (
            NSDBlockExtractor()
        )

    def decode(
        self,
        data: bytes,
        text_offset: int,
    ) -> list[str]:
        """
        Extract readable strings
        around the TEXT block.
        """

        block = (
            self.block_extractor.extract_after_marker(
                data=data,
                marker_offset=text_offset,
                marker_length=4,
                block_length=2048,
            )
        )

        decoded_text = block.decode(
            "latin1",
            errors="ignore",
        )

        tokens = re.findall(
            r"[A-Za-z0-9.\-/]+",
            decoded_text,
        )

        return sorted(
            set(tokens)
        )