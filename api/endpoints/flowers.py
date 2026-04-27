import json
from fastapi import APIRouter
from sqlalchemy.ext.asyncio import AsyncSession
from core.redis_client import redis_db
from typing import List
from schemas import schemas
from models import models
from api.dependence import async_session_dep, async_curr_flower_dep
from crud import crud

router = APIRouter()

@router.post('/', response_model=schemas.FlowerOut)
async def create_flower(
        flower: schemas.FlowerCreate,
        session: AsyncSession = async_session_dep
):
    await crud.create_flower(flower, session)

@router.patch('/', response_model=schemas.FlowerOut)
async def update_flower(
        flower_update: schemas.FlowerUpdate,
        session: AsyncSession = async_session_dep,
        curr_flower: models.Flowers = async_curr_flower_dep
):
    await crud.update_flower(flower_update, session, curr_flower)

@router.get('/', response_model=List[schemas.FlowerOut])
async def get_flowers(
        session: AsyncSession = async_session_dep
):
    redis = redis_db
    cache_key = 'flowers_catalog'

    cached_flowers = redis.get(cache_key)
    if cached_flowers:
        print('Data from Redis cache')
        return json.loads(cached_flowers)

    flowers_db = await crud.get_flowers(session)
    flowers_list = [schemas.FlowerOut.model_validate(flower).model_dump() for flower in flowers_db]

    await redis.set(cache_key, json.dumps(flowers_list), ex=3600)
    return flowers_db

