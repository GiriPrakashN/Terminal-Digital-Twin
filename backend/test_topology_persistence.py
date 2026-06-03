from uuid import uuid4

from app.database.session import SessionLocal

from app.models.vessel import Vessel

from app.nsd.nsd_decoder import (
    NSDDecoder,
)

from app.nsd.nsd_topology_builder import (
    NSDTopologyBuilder,
)

from app.services.vessel_topology_persistence_service import (
    VesselTopologyPersistenceService,
)


def main():

    db = SessionLocal()

    try:

        print(
            "\nLoading NSD..."
        )

        topology = (
            NSDTopologyBuilder()
            .build(
                NSDDecoder().decode(
                    "app/sample_data/MSC.DHAN.MSC DHANTIA F.nsd"
                )
            )
        )

        print(
            "Creating Vessel..."
        )

        vessel = Vessel(
            id=str(uuid4()),
            vessel_code="MSC",
            vessel_name=(
                topology.metadata.vessel_name
            ),
            total_bays=len(
                topology.bays
            ),
            total_rows=9,
            total_tiers=7,
            created_by="system",
            updated_by="system",
        )

        db.add(
            vessel
        )

        db.flush()

        print(
            "Persisting Topology..."
        )

        result = (
            VesselTopologyPersistenceService()
            .persist(
                db=db,
                vessel=vessel,
                topology=topology,
            )
        )

        print(
            "\nSUCCESS"
        )

        print(
            result
        )

    except Exception as ex:

        db.rollback()

        print(
            "\nFAILED"
        )

        print(
            type(ex).__name__
        )

        print(
            str(ex)
        )

        raise

    finally:

        db.close()


if __name__ == "__main__":

    main()