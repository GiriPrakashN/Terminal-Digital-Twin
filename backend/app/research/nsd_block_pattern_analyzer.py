from collections import Counter

FILE_PATH = (
    "temp_MSC.DHAN.MSC DHANTIA F.nsd"
)

BLOCKS = [
    "SHDH",
    "CSAD",
    "STKA",
]

with open(
    FILE_PATH,
    "rb",
) as file:

    data = file.read()

for block in BLOCKS:

    offset = data.find(
        block.encode()
    )

    print(
        f"\n========== {block} =========="
    )

    chunk = data[
        offset:
        offset + 2048
    ]

    two_byte_patterns = Counter()

    for index in range(
        len(chunk) - 1
    ):

        pattern = (
            chunk[index],
            chunk[index + 1],
        )

        two_byte_patterns[
            pattern
        ] += 1

    for pattern, count in (
        two_byte_patterns
        .most_common(30)
    ):

        print(
            f"{pattern} -> {count}"
        )