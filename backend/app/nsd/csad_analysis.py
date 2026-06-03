from collections import Counter

from app.nsd.nsd_binary_reader import (
    NSDBinaryReader,
)
from app.nsd.nsd_block_locator import (
    NSDBlockLocator,
)
from app.nsd.nsd_block_extractor import (
    NSDBlockExtractor,
)


def analyze_as_unsigned_shorts(
    block: bytes,
    field_size: int,
) -> None:

    total_records = (
        len(block) // field_size
    )

    print()
    print("=" * 80)
    print(
        f"RECORD SIZE = {field_size}"
    )
    print(
        f"TOTAL RECORDS = {total_records}"
    )
    print("=" * 80)

    field_counters = {}

    for field_index in range(
        field_size // 2
    ):
        field_counters[
            field_index
        ] = Counter()

    for offset in range(
        0,
        len(block),
        field_size,
    ):

        record = block[
            offset:
            offset + field_size
        ]

        if len(record) < field_size:
            break

        values = []

        for i in range(
            0,
            field_size,
            2,
        ):

            value = int.from_bytes(
                record[i:i + 2],
                byteorder="big",
            )

            values.append(
                value
            )

        for index, value in enumerate(
            values
        ):
            field_counters[
                index
            ][value] += 1

    for field_index, counter in (
        field_counters.items()
    ):

        print()
        print(
            f"FIELD {field_index + 1}"
        )

        print(
            "Unique:",
            len(counter),
        )

        print(
            "Top Values:"
        )

        for value, count in (
            counter.most_common(15)
        ):
            print(
                value,
                "->",
                count,
            )


def main():

    reader = NSDBinaryReader()

    data = reader.read(
        "app/sample_data/MSC.DHAN.MSC DHANTIA F.nsd"
    )

    locator = NSDBlockLocator()

    results = locator.locate_blocks(
        data
    )

    csad_offset = (
        results["CSAD"][0]
    )

    extractor = (
        NSDBlockExtractor()
    )

    block = (
        extractor.extract_after_marker(
            data=data,
            marker_offset=csad_offset,
            marker_length=4,
            block_length=4096,
        )
    )

    print()
    print(
        f"CSAD Offset: {csad_offset}"
    )

    print(
        f"Block Length: {len(block)}"
    )

    analyze_as_unsigned_shorts(
        block,
        16,
    )

    analyze_as_unsigned_shorts(
        block,
        32,
    )


if __name__ == "__main__":
    main()