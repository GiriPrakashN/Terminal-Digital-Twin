from functools import lru_cache
from pathlib import Path
from urllib.parse import quote_plus
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    """
    Centralized application configuration.

    Loads environment variables from .env
    and exposes strongly typed settings.
    """

    # ---------------------------------------------------------
    # Application
    # ---------------------------------------------------------

    APP_NAME: str
    APP_ENV: str

    APP_HOST: str
    APP_PORT: int

    API_V1_PREFIX: str

    # ---------------------------------------------------------
    # Database
    # ---------------------------------------------------------

    POSTGRES_HOST: str
    POSTGRES_PORT: int
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str

    DATABASE_ECHO: bool = False

    # ---------------------------------------------------------
    # Logging
    # ---------------------------------------------------------

    LOG_LEVEL: str = "INFO"

    # ---------------------------------------------------------
    # Environment File Configuration
    # ---------------------------------------------------------

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
    )

    # ---------------------------------------------------------
    # Database URL Builder
    # ---------------------------------------------------------

    @property
    def database_url(self) -> str:
        """
        Build PostgreSQL connection URL.
        """
        encoded_password = quote_plus(self.POSTGRES_PASSWORD)  
            
        return (
            f"postgresql+psycopg://"
            f"{self.POSTGRES_USER}:"
            f"{encoded_password}@"
            f"{self.POSTGRES_HOST}:"
            f"{self.POSTGRES_PORT}/"
            f"{self.POSTGRES_DB}"
        )


@lru_cache
def get_settings() -> Settings:
    """
    Cached application settings instance.
    """

    return Settings()


settings = get_settings()