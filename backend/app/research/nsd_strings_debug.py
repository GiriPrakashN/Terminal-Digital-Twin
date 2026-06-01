import json

from app.parsers.nsd_binary_inspector import (
    NSDBinaryInspector,
)

result = (
    NSDBinaryInspector()
    .inspect_binary_structure(
        "temp_MSC.DHAN.MSC DHANTIA F.nsd"
    )
)

print("\nASCII STRINGS\n")

for item in result["ascii_strings"][:500]:
    print(item)