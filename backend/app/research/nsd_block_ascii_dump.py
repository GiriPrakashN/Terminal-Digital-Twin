BLOCKS = [
    "SHDH",
    "CSAD",
    "STKA",
]

FILE_PATH = (
    "temp_MSC.DHAN.MSC DHANTIA F.nsd"
)

with open(
    FILE_PATH,
    "rb",
) as file:

    data = file.read()

for block in BLOCKS:

    offset = data.find(
        block.encode()
    )

    if offset == -1:
        continue

    print(
        f"\n========== {block} ==========\n"
    )

    start = offset

    end = min(
        len(data),
        offset + 2000,
    )

    chunk = data[start:end]

    current = []

    discovered = []

    for byte in chunk:

        if 32 <= byte <= 126:

            current.append(
                chr(byte)
            )

        else:

            if len(current) >= 3:

                discovered.append(
                    "".join(current)
                )

            current = []

    unique = []

    seen = set()

    for value in discovered:

        if value in seen:
            continue

        seen.add(value)

        unique.append(
            value
        )

    for value in unique:

        print(value)