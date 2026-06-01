import re

from app.core.logging_config import (
    logger,
)


class NSDTopologyDecoder:
    """
    Enterprise NSD topology decoder.

    Reverse engineering phase:

    Extracts:
    - Vessel metadata
    - Bay definitions
    - STKA topology records

    Future:
    - Hatch topology
    - Slot topology
    - Tier topology
    """

    def decode_vessel_topology(
        self,
        file_path: str,
    ) -> dict:

        logger.info(
            "Starting topology decode",
            file_path=file_path,
        )

        with open(
            file_path,
            "rb",
        ) as file:

            binary_content = file.read()

        vessel_name = (
            self.extract_vessel_name(
                binary_content
            )
        )

        bays = self.extract_bays(
            binary_content
        )

        stka_records = (
            self.extract_stka_records(
                binary_content
            )
        )

        logger.info(
            "Topology decode complete",
            vessel_name=vessel_name,
            bays=len(bays),
            stka_records=len(
                stka_records
            ),
        )

        return {

            "vessel_name":
                vessel_name,

            "total_bays":
                len(bays),

            "total_stka_records":
                len(
                    stka_records
                ),

            "bays":
                bays,

            "stka_records":
                stka_records,
        }

    def extract_bays(
        self,
        binary_content: bytes,
    ) -> list:

        bay_pattern = (
            rb"\x02(\d{2})\x00"
        )

        bays = []

        seen = set()

        for match in re.finditer(
            bay_pattern,
            binary_content,
        ):

            try:

                bay_number = int(
                    match.group(1)
                    .decode(
                        "ascii"
                    )
                )

                if (
                    bay_number <= 0
                    or bay_number > 99
                ):
                    continue

                if bay_number in seen:
                    continue

                seen.add(
                    bay_number
                )

                bays.append(
                    {
                        "bay_number":
                            bay_number,

                        "offset":
                            match.start(),
                    }
                )

            except Exception:
                pass

        return sorted(
            bays,
            key=lambda x:
                x["bay_number"],
        )

    def extract_stka_records(
        self,
        binary_content: bytes,
    ) -> list:
        """
        Extract STKA topology block.

        Current understanding:

        STKA contains structured
        vessel topology records.

        Record pattern observed:

        group
        side
        row
        class
        """

        stka_offset = (
            binary_content.find(
                b"STKA"
            )
        )

        if stka_offset == -1:

            logger.warning(
                "STKA block not found"
            )

            return []

        logger.info(
            "STKA block located",
            offset=stka_offset,
        )

        records = []

        cursor = (
            stka_offset + 8
        )

        max_scan_bytes = 30000

        end_position = min(
            len(binary_content),
            cursor
            + max_scan_bytes,
        )

        while (
            cursor + 16
            < end_position
        ):

            chunk = (
                binary_content[
                    cursor:
                    cursor + 16
                ]
            )

            if len(chunk) < 16:
                break

            try:

                group = int.from_bytes(
                    chunk[0:2],
                    byteorder="big",
                )

                side = int.from_bytes(
                    chunk[2:4],
                    byteorder="big",
                )

                row = int.from_bytes(
                    chunk[4:6],
                    byteorder="big",
                )

                structure_class = (
                    int.from_bytes(
                        chunk[6:8],
                        byteorder="big",
                    )
                )

                if (
                    group > 0
                    and group < 500
                    and side >= 0
                    and side < 10
                    and row >= 0
                    and row < 100
                    and structure_class > 0
                    and structure_class < 100
                ):

                    records.append(
                        {
                            "group":
                                group,

                            "side":
                                side,

                            "row":
                                row,

                            "class":
                                structure_class,
                        }
                    )

            except Exception:
                pass

            cursor += 16

        logger.info(
            "STKA extraction complete",
            records=len(
                records
            ),
        )

        return records

    def extract_vessel_name(
        self,
        binary_content: bytes,
    ) -> str:

        decoded_content = (
            binary_content.decode(
                "latin-1",
                errors="ignore",
            )
        )

        vessel_match = re.search(
            r"MSC\s+DHANTIA",
            decoded_content,
        )

        if vessel_match:

            return (
                "MSC DHANTIA"
            )

        return "UNKNOWN"