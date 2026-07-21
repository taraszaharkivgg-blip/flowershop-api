from fastapi import HTTPException
from typing import Annotated
from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.db.database import get_session
from src.models import models

async_session_dep = Annotated[AsyncSession, Depends(get_session)]

async def current_flower_dep(
        flower_id: int,
        session: async_session_dep
):
    query = select(models.Flowers).where(models.Flowers.id == flower_id)
    result = await session.execute(query)
    flower = result.scalar_one_or_none()
    if not flower:
        raise HTTPException(status_code=404, detail='Flower not found')
    else:
        return flower

async_curr_flower_dep = Annotated[models.Flowers, Depends(current_flower_dep)]

async def current_customer_dep(
        customer_id: int,
        session: async_session_dep

):
    query = select(models.Customers).where(models.Customers.id == customer_id)
    result = await session.execute(query)
    customer = result.scalar_one_or_none()
    if not customer:
        raise HTTPException(status_code=404, detail='Customer not found')
    else:
        return customer

async_curr_customer_dep = Annotated[models.Customers, Depends(current_customer_dep)]

