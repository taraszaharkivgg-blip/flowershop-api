from fastapi import APIRouter, status, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated, List
from fastapi_cache.decorator import cache
from fastapi_cache import FastAPICache

from src.core.config import RedisKeys
from src.schemas.schemas import FlowerOut, FlowerCreate, FlowerUpdate
from src.api.dependence import async_session_dep, async_curr_flower_dep
import src.crud.crud_flower as crud
import src.models.models as models

router = APIRouter()

@router.post('/', response_model=FlowerOut, status_code=status.HTTP_201_CREATED)
async def add_flower(
        flower: FlowerCreate,
        session: async_session_dep
):
    try:
        new_flower = await crud.create_flower(flower=flower, session=session)
        await FastAPICache.clear(namespace=RedisKeys.FLOWERS_CATALOG)
        return new_flower
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Квітка з таким ім'ям вже існує в каталозі!"
        )

@router.patch('/{flower_id}', response_model=FlowerOut)
async def update_flower(
        flower_update: FlowerUpdate,
        session: async_session_dep,
        curr_flower: async_curr_flower_dep
):
    updated_flower = await crud.update_flower(flower_update=flower_update, session=session, curr_flower=curr_flower)
    await FastAPICache.clear(namespace=RedisKeys.FLOWERS_CATALOG)
    return updated_flower

@router.get('/', response_model=List[FlowerOut])
@cache(expire=3600, namespace=RedisKeys.FLOWERS_CATALOG)
async def get_flowers(
        session: async_session_dep
):
    try:
        return await crud.get_flowers(session=session)
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Квітка з таким ім'ям вже існує в каталозі!"
        )

