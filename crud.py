from sqlalchemy.orm import Session
from sqlalchemy import asc, desc
import models
import schemas
import os
import shutil
from fastapi import UploadFile
from auth import (
    get_password_hash,
    verify_password,
    create_access_token,
    create_refresh_token
)
def register_user(db: Session, user: schemas.UserRegister):

    existing_email = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if existing_email:
        return None

    db_user = models.User(
        username=user.username,
        email=user.email,
        password=get_password_hash(user.password),
        role="User"
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user
def login_user(db: Session, login: schemas.UserLogin):

    user = db.query(models.User).filter(
        models.User.email == login.email
    ).first()

    if not user:
        return None

    if not verify_password(login.password, user.password):
        return None

    access_token = create_access_token(
        {
            "sub": user.email
        }
    )

    refresh_token = create_refresh_token(
        {
            "sub": user.email
        }
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }
def create_user(db: Session, user: schemas.UserCreate):

    db_user = models.User(
        username=user.username,
        email=user.email,
        password=get_password_hash(user.password),
        role=user.role
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user
def get_users(
    db: Session,
    skip: int = 0,
    limit: int = 10
):

    return db.query(models.User).filter(
        models.User.is_deleted == False
    ).offset(skip).limit(limit).all()
def get_user(
    db: Session,
    user_id: int
):

    return db.query(models.User).filter(
        models.User.id == user_id,
        models.User.is_deleted == False
    ).first()

def soft_delete_user(
    db: Session,
    user_id: int
):

    user = get_user(db, user_id)

    if not user:
        return None

    user.is_deleted = True

    db.commit()

    return user
def restore_user(
    db: Session,
    user_id: int
):

    user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if not user:
        return None

    user.is_deleted = False

    db.commit()

    return user


def update_user(db: Session, user_id: int, user: schemas.UserUpdate):

    db_user = get_user(db, user_id)

    if not db_user:
        return None

    if user.username is not None:
        db_user.username = user.username

    if user.email is not None:
        db_user.email = user.email

    if user.password is not None:
        db_user.password = get_password_hash(user.password)

    if user.role is not None:
        db_user.role = user.role

    db.commit()
    db.refresh(db_user)

    return db_user



def search_users(db: Session, keyword: str):

    return db.query(models.User).filter(
        models.User.username.ilike(f"%{keyword}%"),
        models.User.is_deleted == False
    ).all()



def sort_users(db: Session, order: str = "asc"):

    if order.lower() == "desc":
        return db.query(models.User).filter(
            models.User.is_deleted == False
        ).order_by(desc(models.User.username)).all()

    return db.query(models.User).filter(
        models.User.is_deleted == False
    ).order_by(asc(models.User.username)).all()



def filter_users(db: Session, role: str):

    return db.query(models.User).filter(
        models.User.role == role,
        models.User.is_deleted == False
    ).all()



def create_category(db: Session, category: schemas.CategoryCreate):

    db_category = models.Category(
        category_name=category.category_name,
        description=category.description
    )

    db.add(db_category)
    db.commit()
    db.refresh(db_category)

    return db_category



def get_categories(db: Session):

    return db.query(models.Category).all()



def get_category(db: Session, category_id: int):

    return db.query(models.Category).filter(
        models.Category.id == category_id
    ).first()



def update_category(
    db: Session,
    category_id: int,
    category: schemas.CategoryUpdate
):

    db_category = get_category(db, category_id)

    if not db_category:
        return None

    if category.category_name is not None:
        db_category.category_name = category.category_name

    if category.description is not None:
        db_category.description = category.description

    db.commit()
    db.refresh(db_category)

    return db_category


def delete_category(db: Session, category_id: int):

    db_category = get_category(db, category_id)

    if not db_category:
        return None

    db.delete(db_category)
    db.commit()

    return db_category



def create_product(db: Session, product: schemas.ProductCreate):

    db_product = models.Product(
        category_id=product.category_id,
        product_name=product.product_name,
        description=product.description,
        price=product.price,
        stock=product.stock
    )

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product



def get_products(
    db: Session,
    skip: int = 0,
    limit: int = 10
):

    return (
        db.query(models.Product)
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_product(
    db: Session,
    product_id: int
):

    return (
        db.query(models.Product)
        .filter(models.Product.id == product_id)
        .first()
    )



def search_products(
    db: Session,
    keyword: str
):

    return (
        db.query(models.Product)
        .filter(
            models.Product.product_name.ilike(f"%{keyword}%")
        )
        .all()
    )



def filter_products(
    db: Session,
    category_id: int
):

    return (
        db.query(models.Product)
        .filter(models.Product.category_id == category_id)
        .all()
    )



def sort_products(
    db: Session,
    order: str = "asc"
):

    if order.lower() == "desc":

        return (
            db.query(models.Product)
            .order_by(desc(models.Product.price))
            .all()
        )

    return (
        db.query(models.Product)
        .order_by(asc(models.Product.price))
        .all()
    )



def update_product(
    db: Session,
    product_id: int,
    product: schemas.ProductUpdate
):

    db_product = get_product(db, product_id)

    if not db_product:
        return None

    if product.category_id is not None:
        db_product.category_id = product.category_id

    if product.product_name is not None:
        db_product.product_name = product.product_name

    if product.description is not None:
        db_product.description = product.description

    if product.price is not None:
        db_product.price = product.price

    if product.stock is not None:
        db_product.stock = product.stock

    if product.image_url is not None:
        db_product.image_url = product.image_url

    db.commit()
    db.refresh(db_product)

    return db_product



def delete_product(
    db: Session,
    product_id: int
):

    db_product = get_product(db, product_id)

    if not db_product:
        return None

    db.delete(db_product)
    db.commit()

    return db_product


def create_order(db: Session, order: schemas.OrderCreate):

    try:

        db_order = models.Order(
            user_id=order.user_id,
            status=order.status,
            total_amount=order.total_amount
        )

        db.add(db_order)
        db.flush()

        for item in order.items:

            product = db.query(models.Product).filter(
                models.Product.id == item.product_id
            ).first()

            if not product:
                db.rollback()
                return None

            if product.stock < item.quantity:
                db.rollback()
                return None

            product.stock -= item.quantity

            order_item = models.OrderItem(
                order_id=db_order.id,
                product_id=item.product_id,
                quantity=item.quantity,
                price=item.price
            )

            db.add(order_item)

        db.commit()
        db.refresh(db_order)

        return db_order

    except Exception:

        db.rollback()
        raise



def get_orders(
    db: Session,
    skip: int = 0,
    limit: int = 10
):

    return (
        db.query(models.Order)
        .offset(skip)
        .limit(limit)
        .all()
    )



def get_order(
    db: Session,
    order_id: int
):

    return (
        db.query(models.Order)
        .filter(models.Order.id == order_id)
        .first()
    )


def order_history(
    db: Session,
    user_id: int
):

    return (
        db.query(models.Order)
        .filter(models.Order.user_id == user_id)
        .all()
    )
    
    import os
import shutil
from fastapi import UploadFile



def update_order(
    db: Session,
    order_id: int,
    order: schemas.OrderUpdate
):

    db_order = get_order(db, order_id)

    if not db_order:
        return None

    if order.status is not None:
        db_order.status = order.status

    if order.total_amount is not None:
        db_order.total_amount = order.total_amount

    db.commit()
    db.refresh(db_order)

    return db_order


def cancel_order(
    db: Session,
    order_id: int
):

    db_order = get_order(db, order_id)

    if not db_order:
        return None

    if db_order.status == "Cancelled":
        return db_order

    # Restore Product Stock
    for item in db_order.items:

        product = db.query(models.Product).filter(
            models.Product.id == item.product_id
        ).first()

        if product:
            product.stock += item.quantity

    db_order.status = "Cancelled"

    db.commit()
    db.refresh(db_order)

    return db_order



def upload_product_image(
    db: Session,
    product_id: int,
    file: UploadFile
):

    db_product = get_product(db, product_id)

    if not db_product:
        return None

    upload_dir = "uploads/products"

    os.makedirs(upload_dir, exist_ok=True)

    file_path = os.path.join(
        upload_dir,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    db_product.image_url = file.filename

    db.commit()
    db.refresh(db_product)

    return db_product


def delete_product_image(
    db: Session,
    product_id: int
):

    db_product = get_product(db, product_id)

    if not db_product:
        return None

    if db_product.image_url:

        image_path = os.path.join(
            "uploads/products",
            db_product.image_url
        )

        if os.path.exists(image_path):
            os.remove(image_path)

        db_product.image_url = None

        db.commit()

    return db_product