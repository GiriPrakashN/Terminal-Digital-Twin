from app.parsers.nsd_binary_inspector import (
    NSDBinaryInspector,
)

with open(
    "temp_MSC.DHAN.MSC DHANTIA F.nsd",
    "rb",
) as file:

    binary_content = file.read()

targets = [
    b"Hatch",
    b"MSC DHANTIA F",
    b"SHDH",
    b"DHOL",
    b"STKA",
]

for target in targets:

    offset = binary_content.find(
        target
    )

    print(
        "\n===================="
    )

    print(
        target.decode(
            errors="ignore"
        )
    )

    print(
        "OFFSET:",
        offset,
    )

    start = max(
        0,
        offset - 120,
    )

    end = min(
        len(binary_content),
        offset + 120,
    )

    chunk = binary_content[
        start:end
    ]

    print(
        chunk.hex(" ")
    )