with open(
    "temp_MSC.DHAN.MSC DHANTIA F.nsd",
    "rb",
) as file:

    data = file.read()

offset = data.find(
    b"STKA"
)

print(
    "STKA OFFSET:",
    offset,
)

start = offset

end = offset + 1500

chunk = data[start:end]

for i in range(
    0,
    len(chunk),
    16,
):

    row = chunk[
        i:i+16
    ]

    hex_values = " ".join(
        f"{b:02X}"
        for b in row
    )

    print(
        f"{offset+i:08d}",
        hex_values,
    )