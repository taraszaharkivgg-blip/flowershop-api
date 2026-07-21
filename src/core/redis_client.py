import redis.asyncio as redis

redis_db: redis.Redis | None = None

async def init_redis():
    global redis_db
    redis_db = await redis.Redis(
        host='redis',
        port=6379,
        decode_responses=True
    )

async def close_redis():
    global redis_db
    if redis_db is not None:
        await redis_db.close()