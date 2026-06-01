from typing import Generic
from typing import Type
from typing import TypeVar

from sqlalchemy.orm import Session

from app.models.base import BaseModel


ModelType = TypeVar("ModelType", bound=BaseModel)


class BaseRepository(Generic[ModelType]):
    """
    Enterprise base repository layer.
    """

    def __init__(
        self,
        model: Type[ModelType],
        db_session: Session,
    ) -> None:
        self.model = model
        self.db_session = db_session

    def create(
        self,
        entity: ModelType,
    ) -> ModelType:
        """
        Persist entity.
        """

        self.db_session.add(entity)
        self.db_session.commit()
        self.db_session.refresh(entity)

        return entity

    def get_by_id(
        self,
        entity_id: str,
    ) -> ModelType | None:
        """
        Retrieve entity by identifier.
        """

        return (
            self.db_session.query(self.model)
            .filter(self.model.id == entity_id)
            .first()
        )

    def get_all(self) -> list[ModelType]:
        """
        Retrieve all entities.
        """

        return self.db_session.query(self.model).all()

    def delete(
        self,
        entity: ModelType,
    ) -> None:
        """
        Delete entity.
        """

        self.db_session.delete(entity)
        self.db_session.commit()