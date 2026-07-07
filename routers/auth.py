from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

import crud
import schemas
from auth import create_access_token, create_refresh_token, decode_token
from database import get_db

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)



@router.post("/register")
def register(
    user: schemas.UserRegister,
    db: Session = Depends(get_db)
):

    db_user = crud.register_user(db, user)

    if db_user is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists"
        )

    return {
        "message": "User Registered Successfully",
        "data": db_user
    }



@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    login_data = schemas.UserLogin(
        email=form_data.username,
        password=form_data.password
    )

    token = crud.login_user(db, login_data)

    if token is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Email or Password"
        )

    return token



@router.post("/refresh")
def refresh_token(
    token: str
):

    payload = decode_token(token)

    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Refresh Token"
        )

    email = payload.get("sub")

    access_token = create_access_token(
        {
            "sub": email
        }
    )

    refresh_token = create_refresh_token(
        {
            "sub": email
        }
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }