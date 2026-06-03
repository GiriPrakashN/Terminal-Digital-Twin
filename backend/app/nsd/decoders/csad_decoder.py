import struct

from app.nsd.models.csad_record import (
    CSADRecord,
)


class CSADDecoder:
    """
    Decode raw CSAD records.

    No topology assumptions.
    """

    RECORD_SIZE = 16

    def decode(
        self,
        block_data: bytes,
    ) -> list[CSADRecord]:

        records = []

        for offset in range(
            0,
            len(block_data),
            self.RECORD_SIZE,
        ):

            chunk = block_data[
                offset:
                offset + self.RECORD_SIZE
            ]

            if len(chunk) < self.RECORD_SIZE:
                break

            values = struct.unpack(
                ">8H",
                chunk,
            )

            records.append(
                CSADRecord(
                    field_1=values[0],
                    field_2=values[1],
                    field_3=values[2],
                    field_4=values[3],
                    field_5=values[4],
                    field_6=values[5],
                    field_7=values[6],
                    field_8=values[7],
                )
            )

        return records