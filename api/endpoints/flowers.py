from fastapi import APIRouter
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.schemas import FlowerOut
from api.dependence import async_session

router = APIRouter()

@router.post('/', response_model=FlowerOut)
async def create_flower(session: AsyncSession = async_session):
    pass

@router.patch('/', response_model=FlowerOut)
async def update_flower(session: AsyncSession = async_session):
    pass

@router.get('/', response_model=FlowerOut)
async def get_flowers(session: AsyncSession = async_session):
    pass
