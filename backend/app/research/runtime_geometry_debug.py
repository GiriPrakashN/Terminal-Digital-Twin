from pprint import pprint

from app.services.vessel_runtime_geometry_service import (
    VesselRuntimeGeometryService,
)

service = (
    VesselRuntimeGeometryService()
)

result = (
    service.generate_runtime_geometry(
        "temp_MSC.DHAN.MSC DHANTIA F.nsd"
    )
)

pprint(result)