from collections import defaultdict


class NSDBlockLocator:
    """
    Production-grade NSD block locator.

    Responsible only for locating
    known block markers within
    NSD binary content.

    No decoding logic belongs here.
    """

    DEFAULT_MARKERS = [
        b"ISO",
        b"STKA",
        b"CSAD",
        b"TEXT",
        b"Hatch",
        b"PICT",
        b"VER1",
        b"MSC",
    ]

    def find_marker_offsets(
        self,
        data: bytes,
        marker: bytes,
    ) -> list[int]:
        """
        Find all offsets for a marker.
        """

        offsets: list[int] = []

        cursor = 0

        while True:

            position = data.find(
                marker,
                cursor,
            )

            if position == -1:
                break

            offsets.append(
                position
            )

            cursor = position + 1

        return offsets

    def locate_blocks(
        self,
        data: bytes,
        markers: list[bytes] | None = None,
    ) -> dict:
        """
        Locate all configured markers.
        """

        markers = (
            markers
            if markers
            else self.DEFAULT_MARKERS
        )

        results = defaultdict(list)

        for marker in markers:

            results[
                marker.decode(
                    errors="ignore"
                )
            ] = self.find_marker_offsets(
                data=data,
                marker=marker,
            )

        return dict(results)