from logging.config import fileConfig
from pathlib import Path
import sys


BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.append(str(BASE_DIR))

from alembic import context
from sqlalchemy import engine_from_config
from sqlalchemy import pool

from app.core.config import settings
from app.database.session import Base
from app.models import *


config = context.config


database_url = settings.database_url.replace("%", "%%")

config.set_main_option(
    "sqlalchemy.url",
    database_url,
)


if config.config_file_name is not None:
    fileConfig(config.config_file_name)


target_metadata = Base.metadata





def run_migrations_online() -> None:
    """
    Run migrations in online mode.
    """

    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
    connection=connection,
    target_metadata=target_metadata,
    compare_type=True,
    compare_server_default=False,
    include_schemas=True,
    version_table_schema="public",
    include_object=lambda object, name, type_, reflected, compare_to:
        False if name == "alembic_version" else True,
)
        with context.begin_transaction():
            context.run_migrations()


run_migrations_online()