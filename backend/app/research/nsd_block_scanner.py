import re
from collections import defaultdict


NSD_FILE = (
    "temp_MSC.DHAN.MSC DHANTIA F.nsd"
)


def is_valid_block_name(
    value: bytes,
) -> bool:

    if len(value) != 4:
        return False

    return all(
        65 <= byte <= 90
        or 48 <= byte <= 57
        for byte in value
    )


def main():

    with open(
        NSD_FILE,
        "rb",
    ) as file:

        binary_content = file.read()

    discovered_blocks = defaultdict(
        list
    )

    for offset in range(
        len(binary_content) - 4
    ):

        candidate = (
            binary_content[
                offset:offset + 4
            ]
        )

        if not is_valid_block_name(
            candidate
        ):
            continue

        block_name = (
            candidate.decode(
                "ascii",
                errors="ignore",
            )
        )

        discovered_blocks[
            block_name
        ].append(offset)

    print(
        "\n========== NSD BLOCK MAP ==========\n"
    )

    for block_name in sorted(
        discovered_blocks.keys()
    ):

        offsets = (
            discovered_blocks[
                block_name
            ]
        )

        print(
            f"{block_name:<10}"
            f" count={len(offsets):<5}"
            f" offsets={offsets[:10]}"
        )

    print(
        "\n========== SUMMARY ==========\n"
    )

    print(
        f"Total block types: "
        f"{len(discovered_blocks)}"
    )


if __name__ == "__main__":
    main()