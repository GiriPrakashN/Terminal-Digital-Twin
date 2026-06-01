from pathlib import Path


class NSDStructureAnalyzer:

    def __init__(self, file_path: str):
        self.file_path = file_path

        with open(file_path, "rb") as file:
            self.data = file.read()

    def search_marker(
        self,
        marker: bytes,
        context_before: int = 64,
        context_after: int = 128,
    ) -> None:

        print("\n")
        print("=" * 80)
        print(f"SEARCHING FOR: {marker.decode(errors='ignore')}")
        print("=" * 80)

        offset = 0

        while True:

            index = self.data.find(
                marker,
                offset,
            )

            if index == -1:
                break

            print("\n")
            print("-" * 80)
            print(
                f"FOUND AT OFFSET: "
                f"0x{index:08X}"
            )
            print("-" * 80)

            start = max(
                0,
                index - context_before,
            )

            end = min(
                len(self.data),
                index + context_after,
            )

            chunk = self.data[start:end]

            self.print_hex_dump(
                chunk,
                start,
            )

            offset = index + 1

    def print_hex_dump(
        self,
        data: bytes,
        start_offset: int,
    ) -> None:

        for i in range(
            0,
            len(data),
            16,
        ):

            block = data[i:i + 16]

            hex_part = " ".join(
                f"{byte:02X}"
                for byte in block
            )

            ascii_part = "".join(
                chr(byte)
                if 32 <= byte <= 126
                else "."
                for byte in block
            )

            print(
                f"{start_offset + i:08X}  "
                f"{hex_part:<48} "
                f"{ascii_part}"
            )


def main():

    nsd_file = (
        r"temp_MSC.DHAN.MSC DHANTIA F.nsd"
    )

    analyzer = NSDStructureAnalyzer(
        nsd_file
    )

    markers = [
        b"ISO",
        b"TEXT",
        b"VER1",
        b"Hatch",
        b"PICT",
        b"MSC",
    ]

    for marker in markers:

        analyzer.search_marker(
            marker=marker
        )


if __name__ == "__main__":
    main()