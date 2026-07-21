from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException
from jose import jwt

from src.api.dependence import async_session_dep
from src.core.config import settings
from src.models import models
from src.schemas import schemas


async def create_customer(customer: schemas.CustomerCreate, session: async_session_dep):
    customer_info = customer.model_dump(mode='json')
    new_customer = models.Customers(**customer_info)
    session.add(new_customer)
    await session.commit()
    await session.refresh(new_customer)
    return new_customer
    