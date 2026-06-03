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

    extractor = (
        NSDBlockExtractor()
    )

    block = (
        extractor.extract_after_marker(
            data=data,
            marker_offset=stka_offset,
            marker_length=4,
            block_length=4096,
        )
    )

    decoder = STKADecoder()

    records = decoder.decode(
        block
    )

    print()
    print("=" * 100)
    print("STKA NON-ZERO RECORDS")
    print("=" * 100)

    for index, record in enumerate(
        records
    ):

        values = [
            record.field_1,
            record.field_2,
            record.field_3,
            record.field_4,
            record.field_5,
            record.field_6,
            record.field_7,
            record.field_8,
        ]

        non_zero = [
            value
            for value in values
            if value != 0
        ]

        if not non_zero:
            continue

        print(
            f"{index:03d}",
            values,
        )


if __name__ == "__main__":
    main()