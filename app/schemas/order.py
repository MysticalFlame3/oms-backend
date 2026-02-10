from pydantic import BaseModel, Field
from decimal import Decimal
from typing import List


class OrderCreate(BaseModel):
    user_id: int
    product_id: int
    quantity: int = Field(gt=0)


class OrderResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int
    total_price: Decimal

    class Config:
        from_attributes = True


        
class OrderListResponse(BaseModel):
    orders: List[OrderResponse]