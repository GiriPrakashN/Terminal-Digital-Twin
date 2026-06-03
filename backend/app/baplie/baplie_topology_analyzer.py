from app.baplie.baplie_parser import (
    BAPLIEParser,
)


def main():

    parser = BAPLIEParser()

    result = parser.parse(
        "app/sample_data/MDNTSN614AINCCUINCCUBW_E22.EDI"
    )

    slots = result["slots"]

    bays = sorted(
        {
            slot.bay
            for slot in slots
        }
    )

    rows = sorted(
        {
            slot.row
            for slot in slots
        }
    )

    tiers = sorted(
        {
            slot.tier
            for slot in slots
        }
    )

    print()
    print("=" * 80)
    print("BAPLIE TOPOLOGY")
    print("=" * 80)

    print()
    print(
        "Total Slots:",
        len(slots)
    )

    print()
    print(
        "Total Bays:",
        len(bays)
    )

    print(
        "Bay Range:",
        min(bays),
        "->",
        max(bays),
    )

    print(
        "Bays:",
        bays,
    )

    print()
    print(
        "Total Rows:",
        len(rows)
    )

    print(
        "Rows:",
        rows,
    )

    print()
    print(
        "Total Tiers:",
        len(tiers)
    )

    print(
        "Tiers:",
        tiers,
    )


if __name__ == "__main__":
    main()