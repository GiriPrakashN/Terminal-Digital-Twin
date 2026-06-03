import struct

from app.nsd.nsd_binary_reader import (
    NSDBinaryReader,
)
from app.nsd.nsd_block_locator import (
    NSDBlockLocator,
)
from app.nsd.nsd_block_extractor import (
    NSDBlockExtractor,
)


def main():

    reader = NSDBinaryReader()

    data = reader.read(
        "app/sample_data/MSC.DHAN.MSC DHANTIA F.nsd"
    )

    locator = NSDBlockLocator()

    offsets = locator.locate_blocks(
        data
    )

    pict_offset = offsets["PICT"][0]

    extractor = NSDBlockExtractor()

    block = extractor.extract_after_marker(
        data=data,
        marker_offset=pict_offset,
        marker_length=4,
        block_length=4096,
    )

    values = struct.unpack(
        f">{len(block)//2}H",
        block,
    )

    print()
    print("=" * 80)
    print("COORDINATE CANDIDATES")
    print("=" * 80)

    for i in range(0, min(200, len(values)-1), 2):

        x = values[i]
        y = values[i + 1]

        if (
            x < 5000
            and y < 5000
            and x != 65535
            and y != 65535
        ):
            print(
                f"{i//2:03d}",
                f"({x}, {y})"
            )


if __name__ == "__main__":
    main()