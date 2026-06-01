BLOCKS = [
    "VER1",
    "SHDH",
    "DHOL",
    "CSAD",
    "SNL1",
    "PICT",
    "TEXT",
    "OBSD",
    "ASCD",
    "FALD",
    "ROR1",
    "RSTO",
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


offsets = []

for block in BLOCKS:

    offset = data.find(
        block.encode()
    )

    offsets.append(
        (
            block,
            offset,
        )
    )


print(
    "\n========= BLOCK SIZES =========\n"
)

for index, (
    block,
    offset,
) in enumerate(offsets):

    if offset == -1:
        continue

    if (
        index
        < len(offsets) - 1
    ):

        next_offset = (
            offsets[
                index + 1
            ][1]
        )

        size = (
            next_offset
            - offset
        )

    else:

        size = (
            len(data)
            - offset
        )

    print(
        f"{block:<8}"
        f" offset={offset:<8}"
        f" size={size}"
    )