from app.nsd.models.stka_record import (
    STKARecord,
)

from app.nsd.models.stka_relationship import (
    STKARelationship,
)


class STKASemanticDecoder:
    """
    Converts raw STKA records into
    semantic relationships.

    Version 1:
    Builds a relationship graph.

    No vessel assumptions are made.
    """

    def decode(
        self,
        records: list[STKARecord],
    ) -> list[STKARelationship]:

        relationships = []

        for index, record in enumerate(
            records
        ):

            values = [
                record.field_1,
                record.field_2,
                record.field_3,
                record.field_4,
                record.field_5,
                record.field_6,
                record.field_7,
                record.field_8,
            ]

            non_zero = [
                value
                for value in values
                if value != 0
            ]

            if len(non_zero) < 2:
                continue

            relationship = (
                STKARelationship(
                    source_id=non_zero[0],
                    target_id=non_zero[1],
                    relationship_type=(
                        f"PATTERN_{len(non_zero)}"
                    ),
                    raw_record_index=index,
                )
            )

            relationships.append(
                relationship
            )

        return relationships