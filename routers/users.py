from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import crud
import schemas
from database import get_db
from dependencies import admin_required

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post(
    "/",
    response_model=schemas.UserResponse,
    status_code=status.HTTP_201_CREATED
)
def create_user(
    user: schemas.UserCreate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    db_user = crud.create_user(db, user)

    return db_user



@router.get(
    "/",
    response_model=List[schemas.UserResponse]
)
def get_all_users(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    users = crud.get_users(
        db=db,
        skip=skip,
        limit=limit
    )

    return users



@router.get(
    "/{user_id}",
    response_model=schemas.UserResponse
)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    user = crud.get_user(db, user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User Not Found"
        )

    return user



@router.put(
    "/{user_id}",
    response_model=schemas.UserResponse
)
def update_user(
    user_id: int,
    user: schemas.UserUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    updated_user = crud.update_user(
        db=db,
        user_id=user_id,
        user=user
    )

    if updated_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return updated_user



@router.delete("/{user_id}")
def soft_delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    deleted_user = crud.soft_delete_user(
        db=db,
        user_id=user_id
    )

    if deleted_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return {
        "message": "User soft deleted successfully"
    }



@router.put("/restore/{user_id}")
def restore_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    restored_user = crud.restore_user(
        db=db,
        user_id=user_id
    )

    if restored_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return {
        "message": "User restored successfully"
    }
    


@router.get("/search/")
def search_users(
    keyword: str,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    users = crud.search_users(db, keyword)

    return users



@router.get("/sort/")
def sort_users(
    order: str = "asc",
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    users = crud.sort_users(
        db=db,
        order=order
    )

    return users



@router.get("/filter/")
def filter_users(
    role: str,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    users = crud.filter_users(
        db=db,
        role=role
    )

    return users



@router.get("/pagination/")
def pagination(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):

    users = crud.get_users(
        db=db,
        skip=skip,
        limit=limit
    )

    return users

