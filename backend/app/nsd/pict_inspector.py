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

    print()
    print("PICT OFFSET:", pict_offset)

    extractor = NSDBlockExtractor()

    block = extractor.extract_after_marker(
        data=data,
        marker_offset=pict_offset,
        marker_length=4,
        block_length=2048,
    )

    print()
    print("FIRST 64 BYTES")
    print("-" * 80)

    print(block[:64])

    print()
    print("16-BIT BIG ENDIAN VALUES")
    print("-" * 80)

    for i in range(0, 128, 16):

        chunk = block[i:i + 16]

        values = struct.unpack(
            ">8H",
            chunk,
        )

        print(
            f"{i:04d}",
            values,
        )


if __name__ == "__main__":
    main()