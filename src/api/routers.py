from fastapi import APIRouter
from src.api.endpoints.flowers import router as flowers_router

api_router = APIRouter()

api_router.include_router(
    flowers_router,
    prefix='/flowers',
    tags=['Каталог Квітів']
)
