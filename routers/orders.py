from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import crud
import schemas

from database import get_db
from dependencies import user_required

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)



@router.post(
    "/",
    response_model=schemas.OrderResponse,
    status_code=status.HTTP_201_CREATED
)
def create_order(
    order: schemas.OrderCreate,
    db: Session = Depends(get_db),
    current_user=Depends(user_required)
):

    db_order = crud.create_order(db, order)

    if db_order is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unable to create order"
        )

    return db_order



@router.get(
    "/",
    response_model=List[schemas.OrderResponse]
)
def get_orders(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user=Depends(user_required)
):

    return crud.get_orders(
        db=db,
        skip=skip,
        limit=limit
    )



@router.get(
    "/{order_id}",
    response_model=schemas.OrderResponse
)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(user_required)
):

    order = crud.get_order(db, order_id)

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    return order



@router.put(
    "/{order_id}",
    response_model=schemas.OrderResponse
)
def update_order(
    order_id: int,
    order: schemas.OrderUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(user_required)
):

    updated_order = crud.update_order(
        db=db,
        order_id=order_id,
        order=order
    )

    if updated_order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    return updated_order



@router.put("/cancel/{order_id}")
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(user_required)
):

    order = crud.cancel_order(
        db=db,
        order_id=order_id
    )

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    return {
        "message": "Order cancelled successfully"
    }



@router.get("/history/{user_id}")
def order_history(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(user_required)
):

    return crud.order_history(
        db=db,
        user_id=user_id
    )