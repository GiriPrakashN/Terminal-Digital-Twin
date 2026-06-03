from pathlib import Path


class NSDValidator:
    """
    Production-grade NSD file validator.

    Responsible only for validating
    NSD file accessibility and integrity
    before any decoding begins.
    """

    VALID_EXTENSION = ".nsd"

    def validate_file_exists(
        self,
        file_path: str,
    ) -> None:
        """
        Validate file existence.
        """

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"NSD file not found: {file_path}"
            )

        if not path.is_file():
            raise ValueError(
                f"Path is not a file: {file_path}"
            )

    def validate_extension(
        self,
        file_path: str,
    ) -> None:
        """
        Validate NSD extension.
        """

        path = Path(file_path)

        if path.suffix.lower() != self.VALID_EXTENSION:
            raise ValueError(
                f"Invalid file type: {path.suffix}. "
                f"Expected {self.VALID_EXTENSION}"
            )

    def validate_not_empty(
        self,
        file_path: str,
    ) -> None:
        """
        Validate file contains data.
        """

        path = Path(file_path)

        if path.stat().st_size == 0:
            raise ValueError(
                f"NSD file is empty: {file_path}"
            )

    def validate(
        self,
        file_path: str,
    ) -> bool:
        """
        Execute all validation checks.

        Returns:
            bool: True if validation succeeds.

        Raises:
            FileNotFoundError
            ValueError
        """

        self.validate_file_exists(
            file_path
        )

        self.validate_extension(
            file_path
        )

        self.validate_not_empty(
            file_path
        )

        return True