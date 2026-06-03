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

    results = locator.locate_blocks(
        data
    )

    stka_offset = results["STKA"][0]

    extractor = NSDBlockExtractor()

    block = extractor.extract_after_marker(
        data=data,
        marker_offset=stka_offset,
        marker_length=4,
        block_length=4096,
    )

    decoder = STKADecoder()

    records = decoder.decode(
        block
    )

    print(
        "\nTOTAL RECORDS:",
        len(records)
    )

    for field_number in range(1, 9):

        values = [
            getattr(
                record,
                f"field_{field_number}"
            )
            for record in records
        ]

        counter = Counter(
            values
        )

        print()
        print(
            "=" * 80
        )

        print(
            f"FIELD {field_number}"
        )

        print(
            "MIN:",
            min(values)
        )

        print(
            "MAX:",
            max(values)
        )

        print(
            "UNIQUE:",
            len(
                set(values)
            )
        )

        print(
            "TOP VALUES:"
        )

        for value, count in counter.most_common(20):

            print(
                value,
                "->",
                count,
            )


if __name__ == "__main__":
    main()