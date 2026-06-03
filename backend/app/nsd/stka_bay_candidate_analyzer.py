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
from app.nsd.decoders.stka_decoder import (
    STKADecoder,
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

    stka_offset = offsets[
        "STKA"
    ][0]

    extractor = NSDBlockExtractor()

    block = extractor.extract_after_marker(
        data=data,
        marker_offset=stka_offset,
        marker_length=4,
        block_length=4096,
    )

    decoder = STKADecoder()

    records = decoder.decode(block)

    field2_counter = Counter()

    field4_counter = Counter()

    field8_counter = Counter()

    for record in records:

        if record.field_2:
            field2_counter[
                record.field_2
            ] += 1

        if record.field_4:
            field4_counter[
                record.field_4
            ] += 1

        if record.field_8:
            field8_counter[
                record.field_8
            ] += 1

    print()
    print("=" * 80)
    print("FIELD 2")
    print("=" * 80)

    for value, count in sorted(
        field2_counter.items()
    ):
        print(
            value,
            "->",
            count,
        )

    print()
    print("=" * 80)
    print("FIELD 4")
    print("=" * 80)

    for value, count in sorted(
        field4_counter.items()
    ):
        print(
            value,
            "->",
            count,
        )

    print()
    print("=" * 80)
    print("FIELD 8")
    print("=" * 80)

    for value, count in sorted(
        field8_counter.items()
    ):
        print(
            value,
            "->",
            count,
        )


if __name__ == "__main__":
    main()