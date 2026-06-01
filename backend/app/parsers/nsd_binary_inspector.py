from pathlib import Path
import struct
import re


class NSDBinaryInspector:
    """
    Enterprise NSD binary inspector.

    Used for reverse engineering NSD topology.
    """

    def inspect_binary_structure(
        self,
        file_path: str,
    ) -> dict:

        file_path = Path(file_path)

        with open(
            file_path,
            "rb",
        ) as file:

            binary_content = file.read()

        file_size = len(binary_content)

        header_bytes = binary_content[:256]

        hexadecimal_header = (
            header_bytes.hex(" ")
        )

        ascii_header = "".join(
            chr(byte)
            if 32 <= byte <= 126
            else "."
            for byte in header_bytes
        )

        detected_integers = []

        for index in range(
            0,
            min(len(binary_content), 2048),
            4,
        ):

            chunk = binary_content[
                index:index + 4
            ]

            if len(chunk) != 4:
                continue

            try:

                integer_value = (
                    struct.unpack(
                        "<I",
                        chunk,
                    )[0]
                )

                detected_integers.append(
                    {
                        "offset": index,
                        "value": integer_value,
                    }
                )

            except Exception:
                pass

        ascii_strings = []

        current = []

        for byte in binary_content:

            if 32 <= byte <= 126:

                current.append(
                    chr(byte)
                )

            else:

                if len(current) >= 4:

                    ascii_strings.append(
                        "".join(current)
                    )

                current = []

        bay_candidates = []

        for match in re.finditer(
            rb"\x02(\d{2})\x00",
            binary_content,
        ):

            try:

                bay_number = int(
                    match.group(1)
                    .decode("ascii")
                )

                bay_candidates.append(
                    {
                        "offset":
                            match.start(),
                        "bay":
                            bay_number,
                    }
                )

            except Exception:
                pass

        return {
            "file_size":
                file_size,

            "ascii_header":
                ascii_header,

            "hexadecimal_header":
                hexadecimal_header,

            "ascii_strings":
                ascii_strings[:500],

            "detected_integers":
                detected_integers[:500],

            "bay_candidates":
                bay_candidates[:500],
        }