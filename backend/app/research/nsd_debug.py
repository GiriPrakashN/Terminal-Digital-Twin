from app.parsers.nsd_binary_inspector import (
    NSDBinaryInspector,
)

inspector = NSDBinaryInspector()

result = inspector.inspect_binary_structure(
    "temp_MSC.DHAN.MSC DHANTIA F.nsd"
)

print(result)