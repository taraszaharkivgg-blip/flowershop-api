import uvicorn
from fastapi import FastAPI
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend
from redis import asyncio as aioredis
from contextlib import asynccontextmanager

from src.api.routers import api_router
from src.core.redis_client import close_redis
from src.db.database import setup_tables

@asynccontextmanager
async def lifespan(_app: FastAPI):
    await setup_tables()
    print("[DOCKER] Таблиці успішно перевірені/створені!")
    redis = aioredis.from_url("redis://redis", encoding="utf-8", decode_responses=True)
    FastAPICache.init(RedisBackend(redis), prefix="fastapi-cache")
    yield
    await close_redis()

app = FastAPI(
    title='FlowerShop API',
    lifespan=lifespan
)

app.include_router(api_router, prefix='/api/v1')

if __name__ == '__main__':
    uvicorn.run('main:app', host='127.0.0.1', port=8000, reload=True)