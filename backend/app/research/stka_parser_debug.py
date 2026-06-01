with open(
    "temp_MSC.DHAN.MSC DHANTIA F.nsd",
    "rb",
) as file:

    data = file.read()

offset = data.find(
    b"STKA"
)

cursor = offset + 8

for i in range(50):

    record = data[
        cursor:
        cursor + 16
    ]

    print(
        i,
        record.hex(" ")
    )

    cursor += 16