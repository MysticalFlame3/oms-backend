from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.schemas.order import OrderCreate, OrderResponse
from app.models.order import Order
from app.models.product import Product
from app.models.user import User
from app.core.deps import get_db
from app.schemas.order import OrderCreate, OrderResponse, OrderListResponse

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post(
    "",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_order(
    data: OrderCreate,
    db: AsyncSession = Depends(get_db),
):
    # 1. Validate user exists
    user_result = await db.execute(
        select(User).where(User.id == data.user_id)
    )
    user = user_result.scalar_one_or_none()
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    # 2. Validate product exists
    product_result = await db.execute(
        select(Product).where(Product.id == data.product_id)
    )
    product = product_result.scalar_one_or_none()
    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    # 3. Calculate total price
    total_price = product.price * data.quantity

    # 4. Create order
    order = Order(
        user_id=data.user_id,
        product_id=data.product_id,
        quantity=data.quantity,
        total_price=total_price,
    )

    try:
        db.add(order)
        await db.commit()
        await db.refresh(order)
    except IntegrityError:
        await db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Invalid order data",
        )

    return order


@router.get(
    "",
    response_model=OrderListResponse,
)
async def list_orders(
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Order)
    )
    orders = result.scalars().all()

    return {"orders": orders}
