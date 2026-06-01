# extract_nsd_strings.py

import re

with open("temp_MSC.DHAN.MSC DHANTIA F.nsd", "rb") as f:
    data = f.read()

text = data.decode("latin1", errors="ignore")

matches = re.findall(
    r"[ -~]{3,}",
    text
)

with open(
    "decoded_strings.txt",
    "w",
    encoding="utf-8"
) as f:
    for item in matches:
        f.write(item + "\n")

print(
    f"Extracted {len(matches)} strings"
)