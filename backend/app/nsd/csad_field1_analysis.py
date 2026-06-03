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

from app.nsd.decoders.csad_decoder import (
    CSADDecoder,
)


def main() -> None:

    reader = NSDBinaryReader()

    data = reader.read(
        "app/sample_data/MSC.DHAN.MSC DHANTIA F.nsd"
    )

    locator = NSDBlockLocator()

    offsets = locator.locate_blocks(
        data
    )

    csad_offset = offsets["CSAD"][0]

    extractor = NSDBlockExtractor()

    block = extractor.extract_after_marker(
        data=data,
        marker_offset=csad_offset,
        marker_length=4,
        block_length=4096,
    )

    records = CSADDecoder().decode(
        block
    )

    counter = Counter()

    for record in records:
        counter[
            record.field_1
        ] += 1

    print()
    print("=" * 80)
    print("CSAD FIELD 1 DISTRIBUTION")
    print("=" * 80)

    for value, count in sorted(
        counter.items()
    ):
        print(
            f"{value} -> {count}"
        )


if __name__ == "__main__":
    main()
    
    