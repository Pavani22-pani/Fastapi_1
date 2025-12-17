from pydantic import BaseModel, EmailStr,validator
 
from enum import Enum
from typing import Optional


class User(BaseModel):
    username: str
    email: EmailStr
    password: str
    is_staff: bool = False
    is_active: bool = True

    def __repr__(self):
        return f"<User {self.username}>"


class Order(BaseModel):
    PIZZA_SIZES = ("small", "medium", "large", "extra-large")
    ORDER_STATUS = ("pending", "in-transit", "delivered")

    quantity: int
    pizza_size: str
    flavour: str
    order_status: str = "pending"
    user_id: str

    @validator("pizza_size")
    def validate_pizza_size(cls, v):
        if v not in cls.PIZZA_SIZES:
            raise ValueError("Invalid pizza size")
        return v

    @validator("order_status")
    def validate_order_status(cls, v):
        if v not in cls.ORDER_STATUS:
            raise ValueError("Invalid order status")
        return v
