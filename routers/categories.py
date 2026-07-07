from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import crud
import schemas
from database import get_db
from dependencies import admin_required

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.post(
    "/",
    response_model=schemas.CategoryResponse,
    status_code=status.HTTP_201_CREATED
)
def create_category(
    category: schemas.CategoryCreate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    return crud.create_category(db, category)



@router.get(
    "/",
    response_model=List[schemas.CategoryResponse]
)
def get_categories(
    db: Session = Depends(get_db)
):

    return crud.get_categories(db)



@router.get(
    "/{category_id}",
    response_model=schemas.CategoryResponse
)
def get_category(
    category_id: int,
    db: Session = Depends(get_db)
):

    category = crud.get_category(db, category_id)

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    return category



@router.put(
    "/{category_id}",
    response_model=schemas.CategoryResponse
)
def update_category(
    category_id: int,
    category: schemas.CategoryUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    updated_category = crud.update_category(
        db=db,
        category_id=category_id,
        category=category
    )

    if updated_category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    return updated_category



@router.delete("/{category_id}")
def delete_category(
    category_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    deleted_category = crud.delete_category(
        db=db,
        category_id=category_id
    )

    if deleted_category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    return {
        "message": "Category deleted successfully"
    }