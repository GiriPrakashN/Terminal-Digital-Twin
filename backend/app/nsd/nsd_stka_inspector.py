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

    extractor = NSDBlockExtractor()

    results = locator.locate_blocks(
        data
    )

    stka_offset = results["STKA"][0]

    print()
    print("=" * 100)
    print("STKA ANALYSIS")
    print("=" * 100)

    print(
        f"STKA Offset: {stka_offset}"
    )

    payload = extractor.extract_after_marker(
        data=data,
        marker_offset=stka_offset,
        marker_length=4,
        block_length=512,
    )

    print(
        f"Payload Length: {len(payload)} bytes"
    )

    print()

    for record_index in range(32):

        start = record_index * 16

        record = payload[
            start:start + 16
        ]

        if len(record) < 16:
            break

        values = struct.unpack(
            ">8H",
            record,
        )

        print(
            f"\nRecord {record_index:03d}"
        )

        print(
            f"Offset : 0x{start:04X}"
        )

        print(
            "HEX    :",
            record.hex(" ")
        )

        print(
            "VALUES :",
            values
        )

        print(
            "-" * 100
        )


if __name__ == "__main__":
    main()