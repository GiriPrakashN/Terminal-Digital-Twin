from pathlib import Path
import json
import struct


class NSDVesselBuilder:
    """
    Builds a normalized vessel topology from STKA.
    """

    def __init__(self, nsd_file: str):
        self.nsd_file = nsd_file

    def find_stka_offset(self, data: bytes) -> int:
        return data.find(b"STKA")

    def parse_stka_records(self):

        with open(self.nsd_file, "rb") as f:
            data = f.read()

        stka_offset = self.find_stka_offset(data)

        if stka_offset == -1:
            raise ValueError("STKA block not found")

        block = data[stka_offset + 4:]

        vessel_rows = []

        for i in range(0, len(block) - 16, 16):

            record = block[i:i + 16]

            values = struct.unpack(">8H", record)

            non_zero = [v for v in values if v != 0]

            if len(non_zero) < 4:
                continue

            bay = non_zero[0]
            side = non_zero[1]
            row = non_zero[2]
            max_tier = non_zero[3]

            vessel_rows.append(
                {
                    "bay": bay,
                    "side": side,
                    "row": row,
                    "maxTier": max_tier
                }
            )

        return vessel_rows

    def build_vessel(self):

        rows = self.parse_stka_records()

        bays = {}

        for record in rows:

            bay = record["bay"]

            if bay not in bays:
                bays[bay] = {
                    "bay": bay,
                    "rows": []
                }

            bays[bay]["rows"].append(
                {
                    "side": record["side"],
                    "row": record["row"],
                    "maxTier": record["maxTier"]
                }
            )

        vessel = {
            "bayCount": len(bays),
            "bays": sorted(
                bays.values(),
                key=lambda x: x["bay"]
            )
        }

        return vessel

    def export_json(self, output_file="vessel_topology.json"):

        vessel = self.build_vessel()

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(vessel, f, indent=2)

        print()
        print("Generated:", output_file)
        print("Bay Count:", vessel["bayCount"])

        return vessel


if __name__ == "__main__":

    nsd_file = (
        Path(__file__)
        .resolve()
        .parents[2]
        / "temp_MSC.DHAN.MSC DHANTIA F.nsd"
    )

    print(
        f"Using NSD:\n{nsd_file}"
    )

    builder = NSDVesselBuilder(
        str(nsd_file)
    )

    builder.export_json(
        "vessel_topology.json"
    )