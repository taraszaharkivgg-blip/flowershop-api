from sqlalchemy.ext.asyncio import AsyncSession
from src.models import models
from src.schemas import schemas
from src.api.dependence import async_session_dep, async_curr_flower_dep
from sqlalchemy import select

async def create_flower(
        flower: schemas.FlowerCreate,
        session: AsyncSession = async_session_dep
):
    flower_info = flower.model_dump(mode='json')
    new_flower = models.Flowers(**flower_info)
    session.add(new_flower)
    await session.commit()
    await session.refresh(new_flower)
    return new_flower

async def update_flower(
        flower_update: schemas.FlowerUpdate,
        session: AsyncSession = async_session_dep,
        curr_flower: models.Flowers = async_curr_flower_dep
):
    update = flower_update.model_dump(exclude_unset=True)
    for key, value in update.items():
        setattr(curr_flower, key, value)
    session.add(curr_flower)
    await session.commit()
    await session.refresh(curr_flower)
    return curr_flower

async def get_flowers(session: AsyncSession = async_session_dep):
    query = select(models.Flowers)
    result = await session.execute(query)
    flowers = result.scalars().all()
    return flowers