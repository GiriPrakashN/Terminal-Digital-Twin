from pathlib import Path

from app.baplie.baplie_slot_extractor import (
    BAPLIESlotExtractor,
)


class BAPLIEParser:

    def __init__(self):

        self.slot_extractor = (
            BAPLIESlotExtractor()
        )

    def parse(
        self,
        file_path: str,
    ):

        content = Path(
            file_path
        ).read_text(
            encoding="utf-8",
            errors="ignore",
        )

        slots = (
            self.slot_extractor.extract(
                content
            )
        )

        return {
            "slot_count": len(
                slots
            ),
            "slots": slots,
        }