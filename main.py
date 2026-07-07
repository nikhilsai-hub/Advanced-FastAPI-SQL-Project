from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import SQLAlchemyError
import os

from database import engine
import models

from routers import (
    auth,
    users,
    categories,
    products,
    orders
)

from exceptions import (
    validation_exception_handler,
    sqlalchemy_exception_handler,
    general_exception_handler
)

models.Base.metadata.create_all(bind=engine)


os.makedirs("uploads/products", exist_ok=True)

app = FastAPI(
    title="FastAPI SQL Advanced Project",
    description="Advanced FastAPI Project with JWT Authentication, Role-Based Authorization, CRUD Operations, Image Upload, Pagination, Search, Sorting, Filtering, Transactions and Swagger",
    version="1.0.0"
)

app.mount(
    "/uploads",
    StaticFiles(directory="uploads"),
    name="uploads"
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)

app.add_exception_handler(
    SQLAlchemyError,
    sqlalchemy_exception_handler
)

app.add_exception_handler(
    Exception,
    general_exception_handler
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(categories.router)
app.include_router(products.router)
app.include_router(orders.router)

@app.get("/")
def home():

    return {
        "message": "FastAPI SQL Advanced Project Running Successfully"
    }