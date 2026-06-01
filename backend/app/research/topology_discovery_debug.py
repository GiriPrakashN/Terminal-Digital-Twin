import json

from app.parsers.nsd_topology_decoder import (
    NSDTopologyDecoder,
)

NSD_FILE = (
    "temp_MSC.DHAN.MSC DHANTIA F.nsd"
)

result = (
    NSDTopologyDecoder()
    .decode_vessel_topology(
        NSD_FILE
    )
)

print(
    json.dumps(
        result,
        indent=2,
    )
)