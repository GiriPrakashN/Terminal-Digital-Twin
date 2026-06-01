from app.core.logging_config import logger


class VesselTopologyGenerator:
    """
    Enterprise vessel topology generation engine.
    """

    def generate_bay_configuration(
        self,
        total_bays: int,
    ) -> list[dict]:
        """
        Generate vessel bay topology configuration.
        """

        logger.info(
            "Generating vessel bay topology",
            total_bays=total_bays,
        )

        generated_bays: list[dict] = []

        bay_number = 1

        for index in range(total_bays):

            bay_label = str(bay_number).zfill(2)

            generated_bays.append(
                {
                    "bay_number": bay_number,
                    "bay_label": bay_label,
                    "deck_type": "MIXED",
                    "max_rows": 21,
                    "max_tiers": 10,
                }
            )

            logger.info(
                "Generated vessel bay",
                bay_number=bay_number,
                bay_label=bay_label,
            )

            bay_number += 2

        logger.info(
            "Completed vessel bay generation",
            generated_bay_count=len(generated_bays),
        )

        return generated_bays
    def generate_row_configuration(
        self,
        max_rows: int,
    ) -> list[dict]:
        """
        Generate vessel row topology configuration.
        """

        logger.info(
            "Generating vessel row topology",
            max_rows=max_rows,
        )

        generated_rows: list[dict] = []

        # Center row
        generated_rows.append(
            {
                "row_number": 0,
                "row_label": "00",
                "side": "CENTER",
            }
        )

        logger.info(
            "Generated center row",
            row_number=0,
        )

        port_number = 1
        starboard_number = 2

        for _ in range(max_rows // 2):

            generated_rows.append(
                {
                    "row_number": port_number,
                    "row_label": str(port_number).zfill(2),
                    "side": "PORT",
                }
            )

            logger.info(
                "Generated port row",
                row_number=port_number,
            )

            generated_rows.append(
                {
                    "row_number": starboard_number,
                    "row_label": str(starboard_number).zfill(2),
                    "side": "STARBOARD",
                }
            )

            logger.info(
                "Generated starboard row",
                row_number=starboard_number,
            )

            port_number += 2
            starboard_number += 2

        logger.info(
            "Completed vessel row generation",
            generated_row_count=len(generated_rows),
        )

        return generated_rows
      
    def generate_tier_configuration(
        self,
        max_hold_tiers: int,
        max_deck_tiers: int,
    ) -> list[dict]:
        """
        Generate vessel tier topology configuration.
        """

        logger.info(
            "Generating vessel tier topology",
            max_hold_tiers=max_hold_tiers,
            max_deck_tiers=max_deck_tiers,
        )

        generated_tiers: list[dict] = []

        # Hold tiers
        hold_tier = 2

        for _ in range(max_hold_tiers):

            generated_tiers.append(
                {
                    "tier_number": hold_tier,
                    "tier_label": str(hold_tier).zfill(2),
                    "tier_level_type": "HOLD",
                    "is_above_deck": False,
                }
            )

            logger.info(
                "Generated hold tier",
                tier_number=hold_tier,
            )

            hold_tier += 2

        # Deck tiers
        deck_tier = 80

        for _ in range(max_deck_tiers):

            generated_tiers.append(
                {
                    "tier_number": deck_tier,
                    "tier_label": str(deck_tier),
                    "tier_level_type": "DECK",
                    "is_above_deck": True,
                }
            )

            logger.info(
                "Generated deck tier",
                tier_number=deck_tier,
            )

            deck_tier += 2

        logger.info(
            "Completed vessel tier generation",
            generated_tier_count=len(generated_tiers),
        )

        return generated_tiers
  
    def generate_slot_configuration(
        self,
        bay_number: int,
        row_configurations: list[dict],
        tier_configurations: list[dict],
    ) -> list[dict]:
        """
        Generate vessel slot coordinate topology.
        """

        logger.info(
            "Generating slot coordinate topology",
            bay_number=bay_number,
        )

        generated_slots: list[dict] = []

        for row in row_configurations:

            for tier in tier_configurations:

                slot_code = (
                    f"{str(bay_number).zfill(2)}"
                    f"{str(row['row_number']).zfill(2)}"
                    f"{str(tier['tier_number']).zfill(2)}"
                )

                generated_slots.append(
                    {
                        "slot_code": slot_code,
                        "bay_number": bay_number,
                        "row_number": row["row_number"],
                        "tier_number": tier["tier_number"],
                        "iso_position_code": slot_code,
                        "row_side": row["side"],
                        "tier_level_type": tier["tier_level_type"],
                    }
                )

                logger.info(
                    "Generated vessel slot",
                    slot_code=slot_code,
                )

        logger.info(
            "Completed slot coordinate generation",
            generated_slot_count=len(generated_slots),
        )

        return generated_slots