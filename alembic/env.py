import asyncio
import os
from logging.config import fileConfig
from dotenv import load_dotenv

from sqlalchemy import pool
from sqlalchemy.ext.asyncio import async_engine_from_config

from alembic import context

# 1. Завантажуємо .env файл, який лежить у корені проекту
load_dotenv()

# Це стандартна конфігурація Alembic
config = context.config

# Інтерпретуємо файл конфігурації для логування
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# 2. Імпортуємо твій Base (вкажи свій шлях, якщо він відрізняється!)
from src.models.models import Base
target_metadata = Base.metadata

# 3. Збираємо URL бази даних вручну прямо з .env
postgres_user = os.getenv("POSTGRES_USER", "postgres")
postgres_password = os.getenv("POSTGRES_PASSWORD", "")
postgres_db = os.getenv("POSTGRES_DB", "flowershop")
postgres_port = os.getenv("POSTGRES_PORT", "5432")

# Формуємо асинхронний URL
database_url = f"postgresql+asyncpg://{postgres_user}:{postgres_password}@localhost:{postgres_port}/{postgres_db}"

# Примусово згодовуємо цей URL в Alembic
config.set_main_option("sqlalchemy.url", database_url)


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection):
    context.configure(connection=connection, target_metadata=target_metadata)

    with context.begin_transaction():
        context.run_migrations()


async def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    # Виправлено конфіг для нових версій Alembic
    configuration = config.get_section(config.config_ini_section) or {}

    connectable = async_engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()