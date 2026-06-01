from pathlib import Path
import xml.etree.ElementTree as ET
import re
from app.core.logging_config import logger


class NSDParser:
    """
    Enterprise NSD vessel structure parser.
    """

    def validate_nsd_file(
        self,
        file_path: str,
    ) -> None:
        """
        Validate NSD file.
        """

        logger.info(
            "Validating NSD file",
            file_path=file_path,
        )

        file_extension = (
            Path(file_path).suffix.lower()
        )

        if file_extension != ".nsd":

            logger.error(
                "Invalid NSD extension",
                file_extension=file_extension,
            )

            raise ValueError(
                "Invalid NSD file format."
            )

        logger.info(
            "NSD file validation successful",
            file_path=file_path,
        )

    def load_nsd_xml_tree(
        self,
        file_path: str,
    ) -> ET.Element:
        """
        Load NSD XML tree.
        """

        self.validate_nsd_file(
            file_path,
        )

        logger.info(
            "Loading NSD XML structure",
            file_path=file_path,
        )

        xml_tree = ET.parse(
            file_path,
        )

        root_element = xml_tree.getroot()

        logger.info(
            "NSD XML loaded successfully",
            root_tag=root_element.tag,
        )

        return root_element
    
    def inspect_raw_file_content(
        self,
        file_path: str,
    ) -> dict:
        """
        Inspect raw NSD file content.
        """

        logger.info(
            "Inspecting raw NSD file content",
            file_path=file_path,
        )

        with open(
            file_path,
            "rb",
        ) as file:

            raw_bytes = file.read(200)

        hexadecimal_preview = (
            raw_bytes[:50].hex()
        )

        text_preview = (
            raw_bytes[:200]
            .decode(
                "utf-8",
                errors="replace",
            )
        )

        inspection_result = {
            "hex_preview": hexadecimal_preview,
            "text_preview": text_preview,
        }

        logger.info(
            "Completed NSD raw file inspection",
            inspection_result=inspection_result,
        )

        return inspection_result
    
    def extract_readable_tokens(
        self,
        file_path: str,
    ) -> dict:
        """
        Extract readable binary tokens from NSD file.
        """

        logger.info(
            "Extracting readable NSD tokens",
            file_path=file_path,
        )

        with open(
            file_path,
            "rb",
        ) as file:

            binary_content = file.read()

        decoded_content = binary_content.decode(
            "utf-8",
            errors="ignore",
        )

        extracted_tokens = re.findall(
            r"[A-Z0-9\\.\\-_]{2,}",
            decoded_content,
        )

        unique_tokens = sorted(
            list(
                set(
                    extracted_tokens,
                )
            )
        )

        extraction_result = {
            "token_count": len(unique_tokens),
            "tokens": unique_tokens[:200],
        }

        logger.info(
            "Completed NSD token extraction",
            extraction_result=extraction_result,
        )

        return extraction_result
    
    def analyze_binary_segments(
        self,
        file_path: str,
        segment_size: int = 64,
    ) -> dict:
        """
        Analyze repeating NSD binary segments.
        """

        logger.info(
            "Analyzing NSD binary segments",
            file_path=file_path,
            segment_size=segment_size,
        )

        with open(
            file_path,
            "rb",
        ) as file:

            binary_content = file.read()

        total_segments = (
            len(binary_content)
            // segment_size
        )

        analyzed_segments = []

        for segment_index in range(
            min(total_segments, 20)
        ):

            start_position = (
                segment_index * segment_size
            )

            end_position = (
                start_position + segment_size
            )

            segment_bytes = binary_content[
                start_position:end_position
            ]

            hexadecimal_view = (
                segment_bytes.hex()
            )

            readable_view = (
                segment_bytes.decode(
                    "utf-8",
                    errors="ignore",
                )
            )

            analyzed_segments.append(
                {
                    "segment_index": segment_index,
                    "start_position": start_position,
                    "hex_preview": hexadecimal_view[:80],
                    "readable_preview": readable_view,
                }
            )

        analysis_result = {
            "segment_size": segment_size,
            "analyzed_segment_count": len(
                analyzed_segments
            ),
            "segments": analyzed_segments,
        }

        logger.info(
            "Completed NSD binary segment analysis",
            analysis_result=analysis_result,
        )

        return analysis_result
    
    def decode_bay_structure(
        self,
        file_path: str,
    ) -> dict:
        """
        Decode vessel bay structure from NSD binary.
        """

        logger.info(
            "Decoding vessel bay structure",
            file_path=file_path,
        )

        with open(
            file_path,
            "rb",
        ) as file:

            binary_content = file.read()

        decoded_content = binary_content.decode(
            "utf-8",
            errors="ignore",
        )

        bay_matches = re.findall(
            r"\x02(\d{2})",
            decoded_content,
        )

        unique_bays = sorted(
            list(
                set(
                    bay_matches,
                )
            ),
            key=int,
        )

        decoded_bays = []

        for bay_number in unique_bays:

            bay_integer = int(
                bay_number
            )

            bay_type = (
                "PAIRED"
                if bay_integer % 2 == 0
                else "ODD"
            )

            decoded_bays.append(
                {
                    "bay_number": bay_integer,
                    "bay_label": bay_number,
                    "bay_type": bay_type,
                }
            )

        filtered_bays = (
    self.filter_valid_bays(
        decoded_bays
    )
)

        decoding_result = {
            "total_bays": len(
            filtered_bays
    ),
        "bays": filtered_bays,
    }

        logger.info(
            "Completed vessel bay decoding",
            decoding_result=decoding_result,
        )

        return decoding_result
    
    def filter_valid_bays(
        self,
        decoded_bays: list[dict],
    ) -> list[dict]:
        """
        Filter realistic vessel bay topology.
        """

        logger.info(
            "Filtering valid vessel bays",
            detected_bay_count=len(decoded_bays),
        )

        filtered_bays = []

        for bay in decoded_bays:

            bay_number = bay[
                "bay_number"
            ]

            # Skip invalid ranges
            if bay_number <= 0:
                continue

            # Ignore likely row/tier markers
            if bay_number >= 80:
                continue

            filtered_bays.append(
                bay
            )

        logger.info(
            "Completed vessel bay filtering",
            filtered_bay_count=len(
                filtered_bays
            ),
        )

        return filtered_bays