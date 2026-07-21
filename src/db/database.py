import os

from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base

from src.core.config import settings

load_dotenv()

DATABASE_URL = "postgresql+asyncpg://postgres:postgres@localhost:5433/flowershop"

# !!! ДОДАЄМО ЦЕЙ РЯДОК ДЛЯ ПЕРЕВІРКИ !!!
print(f"\n[FASTAPI CONNECTING TO]: {settings.DATABASE_URL}\n")

Base = declarative_base()

async_engine = create_async_engine(
    settings.DATABASE_URL,
    echo = True,
    future = True,
    pool_pre_ping=True,      # ПЕРЕВІРЯЄ конект перед кожним запитом (якщо мертвий — перестворює)
    pool_recycle=30,         # Автоматично закриває і оновлює конект кожні 30 секунд
    pool_size=5,             # Максимум 5 одночасних з'єднань (для локалки за очі)
    max_overflow=10          # Скільки додаткових конектів можна відкрити при піку
)

async_session = async_sessionmaker(
    async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def setup_tables():
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def get_session():
    async with async_session() as session:
        yield session