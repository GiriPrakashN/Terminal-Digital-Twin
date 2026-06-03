from collections import Counter

from app.baplie.baplie_parser import (
    BAPLIEParser,
)


def main():

    parser = BAPLIEParser()

    result = parser.parse(
        "app/sample_data/MDNTSN614AINCCUINCCUBW_E22.EDI"
    )

    slots = result["slots"]

    bay_counter = Counter()

    for slot in slots:

        bay_counter[
            slot.bay
        ] += 1

    print()
    print("=" * 80)
    print("BAY DISTRIBUTION")
    print("=" * 80)

    for bay, count in sorted(
        bay_counter.items()
    ):

        print(
            f"Bay {bay:03d} -> {count}"
        )


if __name__ == "__main__":
    main()