from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from fastapi import UploadFile, File

import crud
import schemas

from database import get_db
from dependencies import admin_required

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)



@router.post(
    "/",
    response_model=schemas.ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def create_product(
    product: schemas.ProductCreate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    return crud.create_product(db, product)



@router.get(
    "/",
    response_model=List[schemas.ProductResponse]
)
def get_products(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):

    return crud.get_products(
        db=db,
        skip=skip,
        limit=limit
    )



@router.get(
    "/{product_id}",
    response_model=schemas.ProductResponse
)
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    product = crud.get_product(db, product_id)

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return product



@router.put(
    "/{product_id}",
    response_model=schemas.ProductResponse
)
def update_product(
    product_id: int,
    product: schemas.ProductUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    updated_product = crud.update_product(
        db=db,
        product_id=product_id,
        product=product
    )

    if updated_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return updated_product



@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    deleted_product = crud.delete_product(
        db=db,
        product_id=product_id
    )

    if deleted_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return {
        "message": "Product deleted successfully"
    }
    
  


@router.get("/search/")
def search_products(
    keyword: str,
    db: Session = Depends(get_db)
):

    return crud.search_products(
        db=db,
        keyword=keyword
    )



@router.get("/sort/")
def sort_products(
    order: str = "asc",
    db: Session = Depends(get_db)
):

    return crud.sort_products(
        db=db,
        order=order
    )



@router.get("/filter/")
def filter_products(
    category_id: int,
    db: Session = Depends(get_db)
):

    return crud.filter_products(
        db=db,
        category_id=category_id
    )



@router.post("/upload/{product_id}")
def upload_product_image(
    product_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    product = crud.upload_product_image(
        db=db,
        product_id=product_id,
        file=file
    )

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return {
        "message": "Image uploaded successfully",
        "product": product
    }



@router.delete("/image/{product_id}")
def delete_product_image(
    product_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    product = crud.delete_product_image(
        db=db,
        product_id=product_id
    )

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return {
        "message": "Image deleted successfully"
    }