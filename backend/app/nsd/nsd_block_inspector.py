from app.nsd.nsd_binary_reader import (
    NSDBinaryReader,
)
from app.nsd.nsd_block_locator import (
    NSDBlockLocator,
)
from app.nsd.nsd_block_extractor import (
    NSDBlockExtractor,
)


def inspect_marker(
    marker_name: str,
    block_length: int = 256,
):

    reader = NSDBinaryReader()

    data = reader.read(
        "app/sample_data/MSC.DHAN.MSC DHANTIA F.nsd"
    )

    locator = NSDBlockLocator()

    extractor = NSDBlockExtractor()

    results = locator.locate_blocks(
        data
    )

    if marker_name not in results:

        print(
            f"{marker_name} not found"
        )

        return

    offset = results[
        marker_name
    ][0]

    print()
    print("=" * 100)
    print(
        f"{marker_name} @ {offset}"
    )
    print("=" * 100)

    start = max(
        0,
        offset - 128,
    )

    end = min(
        len(data),
        offset + block_length,
    )

    chunk = data[
        start:end
    ]

    for i in range(
        0,
        len(chunk),
        16,
    ):

        block = chunk[
            i:i + 16
        ]

        hex_part = " ".join(
            f"{b:02X}"
            for b in block
        )

        ascii_part = "".join(
            chr(b)
            if 32 <= b <= 126
            else "."
            for b in block
        )

        print(
            f"{start+i:08X}  "
            f"{hex_part:<48} "
            f"{ascii_part}"
        )


if __name__ == "__main__":

    inspect_marker("MSC")

    inspect_marker("TEXT")

    inspect_marker("Hatch")

    inspect_marker("VER1")