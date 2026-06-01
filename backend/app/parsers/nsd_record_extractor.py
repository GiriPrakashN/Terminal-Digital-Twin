from pathlib import Path
import struct


NSD_FILE = (
    Path(__file__)
    .resolve()
    .parents[2]
    / "temp_MSC.DHAN.MSC DHANTIA F.nsd"
)


def dump_records(
    block_name: str,
    record_size: int,
):

    with open(
        NSD_FILE,
        "rb",
    ) as file:

        data = file.read()

    offset = data.find(
        block_name.encode()
    )

    print(
        f"\n===== {block_name} ====="
    )

    cursor = offset + 4

    for index in range(50):

        chunk = data[
            cursor:
            cursor + record_size
        ]

        if len(chunk) < record_size:
            break

        values = []

        for i in range(
            0,
            len(chunk),
            2,
        ):

            try:

                value = struct.unpack(
                    ">H",
                    chunk[i:i+2]
                )[0]

                values.append(
                    value
                )

            except Exception:
                pass

        print(
            index,
            values
        )

        cursor += record_size


dump_records(
    "STKA",
    16,
)

dump_records(
    "CSAD",
    32,
)