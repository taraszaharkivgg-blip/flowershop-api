from sqlalchemy import String, Text, Float, Integer, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.db.database import Base
from datetime import datetime
from typing import List

class Admins(Base):
    __tablename__ = 'admins'
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index= True)
    hashed_pwd: Mapped[str] = mapped_column(nullable=False)

class Customers(Base):
    __tablename__ = 'customers'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    phone: Mapped[str] = mapped_column(String(15), unique=True, index=True)

    orders: Mapped[List['Orders']] = relationship(back_populates='customer')

class Flowers(Base):
    __tablename__ = 'flowers'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    price: Mapped[float] = mapped_column(Float)
    quantity: Mapped[int] = mapped_column(Integer, default=0)
    image_url: Mapped[str | None] = mapped_column(Text, nullable=True)

    order_items: Mapped[List['OrderItems']] = relationship(back_populates='flower')

class Orders(Base):
    __tablename__ = 'orders'
    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, index=True)
    delivery_address: Mapped[str] = mapped_column(String(255))
    status: Mapped[str] = mapped_column(String(20), default='pending', index=True)

    customer_id: Mapped[int] = mapped_column(ForeignKey('customers.id', ondelete='CASCADE'), index=True)
    customer: Mapped['Customers'] = relationship(back_populates='orders')
    items: Mapped[List['OrderItems']] = relationship(back_populates='order')

class OrderItems(Base):
    __tablename__ = 'order_items'
    id: Mapped[int] = mapped_column(primary_key=True)
    order_id: Mapped[int] = mapped_column(ForeignKey('orders.id', ondelete='CASCADE'), index=True)
    flower_id: Mapped[int] = mapped_column(ForeignKey('flowers.id', ondelete='CASCADE'), index=True)
    quantity: Mapped[int] = mapped_column(Integer, default=0)
    price_at_purchase: Mapped[float] = mapped_column(Float)

    order: Mapped['Orders'] = relationship(back_populates='items')
    flower: Mapped['Flowers'] = relationship(back_populates='order_items')

