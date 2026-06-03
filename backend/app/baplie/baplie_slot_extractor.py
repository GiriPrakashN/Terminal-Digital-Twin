import re

from app.baplie.models.slot_location import (
    SlotLocation,
)


class BAPLIESlotExtractor:
    """
    Extract slot locations
    from a BAPLIE file.
    """

    LOCATION_PATTERN = re.compile(
    r"LOC\+147\+(\d{7})"
)

    def extract(
        self,
        content: str,
    ) -> list[SlotLocation]:

        locations = []

        discovered = set()

        matches = (
            self.LOCATION_PATTERN.findall(
                content
            )
        )

        for location in matches:

            if location in discovered:
                continue

            discovered.add(
                location
            )

            bay = int(
                location[0:3]
            )

            row = int(
                location[3:5]
            )

            tier = int(
                location[5:7]
            )

            locations.append(
                SlotLocation(
                    location=location,
                    bay=bay,
                    row=row,
                    tier=tier,
                )
            )

        return locations