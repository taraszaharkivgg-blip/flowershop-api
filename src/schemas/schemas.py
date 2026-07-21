from pydantic import BaseModel, EmailStr, Field, ConfigDict, HttpUrl
from typing import List
from src.schemas.validators import Description

class AdminBase(BaseModel):
    email: EmailStr

class AdminCreate(AdminBase):
    hashed_pwd: str = Field(..., min_length=8)

class AdminOut(AdminBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


class CustomerBase(BaseModel):
    name: str = Field(..., max_length=50)

class CustomerCreate(CustomerBase):
    phone: str = Field(..., min_length=10, max_length=15)

class CustomerOut(CustomerBase):
    id: int
    orders_id: List[int] | None = None
    model_config = ConfigDict(from_attributes=True)

class FlowerBase(BaseModel):
    name: str = Field(..., max_length=100)
    price: float
    description: Description = Field(None, max_length=1000)
    quantity: int
    image_url: str | None = None

class FlowerCreate(FlowerBase):
    pass


class FlowerUpdate(BaseModel):
    name: str | None = Field(None, max_length=100)
    price: float | None = None
    description: Description = Field(None, max_length=1000)
    quantity: int | None = None
    image_url: str | None = None

class FlowerOut(FlowerBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class OrderBase(BaseModel):
    created_at: str
    delivery_address: str
    customer_id: int
    items: List[str] | None = None

class OrderCreate(OrderBase):
    pass

class OrderUpdate(OrderBase):
    status: str

class OrderOut(OrderBase):
    id: int
    model_config = ConfigDict(from_attributes=True)