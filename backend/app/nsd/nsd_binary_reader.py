from pathlib import Path

from app.nsd.nsd_validator import (
    NSDValidator,
)


class NSDBinaryReader:
    """
    Production-grade NSD binary reader.

    Responsible only for:
    - File validation
    - Binary loading
    - File metadata retrieval

    No decoding logic belongs here.
    """

    def __init__(self) -> None:
        self.validator = NSDValidator()

    def read(
        self,
        file_path: str,
    ) -> bytes:
        """
        Read NSD binary content.

        Returns:
            bytes
        """

        self.validator.validate(
            file_path
        )

        with open(
            file_path,
            "rb",
        ) as file:

            return file.read()

    def get_file_size(
        self,
        file_path: str,
    ) -> int:
        """
        Return file size in bytes.
        """

        self.validator.validate(
            file_path
        )

        return Path(
            file_path
        ).stat().st_size

    def get_file_name(
        self,
        file_path: str,
    ) -> str:
        """
        Return file name.
        """

        self.validator.validate(
            file_path
        )

        return Path(
            file_path
        ).name

    def get_metadata(
        self,
        file_path: str,
    ) -> dict:
        """
        Return basic file metadata.
        """

        self.validator.validate(
            file_path
        )

        path = Path(
            file_path
        )

        return {
            "file_name": path.name,
            "file_size": path.stat().st_size,
            "extension": path.suffix.lower(),
        }