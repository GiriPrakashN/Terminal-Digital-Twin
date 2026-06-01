from sqlalchemy.orm import Session

from app.models.vessel import Vessel
from app.repositories.base_repository import BaseRepository


class VesselRepository(BaseRepository[Vessel]):
    """
    Vessel repository layer.
    """

    def __init__(
        self,
        db_session: Session,
    ) -> None:
        super().__init__(
            Vessel,
            db_session,
        )

    def get_by_vessel_code(
        self,
        vessel_code: str,
    ) -> Vessel | None:
        """
        Retrieve vessel using vessel code.
        """

        return (
            self.db_session.query(Vessel)
            .filter(Vessel.vessel_code == vessel_code)
            .first()
        )