from app.parsers.nsd_topology_decoder import (
    NSDTopologyDecoder,
)

decoder = NSDTopologyDecoder()

result = decoder.decode_vessel_topology(
    "temp_MSC.DHAN.MSC DHANTIA F.nsd"
)

print(result)