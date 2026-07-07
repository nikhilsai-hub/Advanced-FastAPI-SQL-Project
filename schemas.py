from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional, List
from datetime import datetime
class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str
class UserLogin(BaseModel):
    email: EmailStr
    password: str
class Token(BaseModel):
    access_token: str
    token_type: str
class TokenData(BaseModel):
    email: Optional[str] = None
class UserBase(BaseModel):
    username: str
    email: EmailStr
    role: str = "User"
class UserCreate(UserBase):
    password: str
class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    role: Optional[str] = None
class UserResponse(UserBase):
    id: int
    is_deleted: bool
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
class CategoryBase(BaseModel):
    category_name: str
    description: Optional[str] = None
class CategoryCreate(CategoryBase):
    pass
class CategoryUpdate(BaseModel):
    category_name: Optional[str] = None
    description: Optional[str] = None
class CategoryResponse(CategoryBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
class ProductBase(BaseModel):
    category_id: int
    product_name: str
    description: Optional[str] = None
    price: float
    stock: int
class ProductCreate(ProductBase):
    pass
class ProductUpdate(BaseModel):
    category_id: Optional[int] = None
    product_name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None
    image_url: Optional[str] = None
class ProductResponse(ProductBase):
    id: int
    image_url: Optional[str]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)  
class OrderItemBase(BaseModel):
    product_id: int
    quantity: int
    price: float
class OrderItemCreate(OrderItemBase):
    pass
class OrderItemResponse(OrderItemBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
    
class OrderBase(BaseModel):
    user_id: int
    status: str = "Pending"
    total_amount: float
class OrderCreate(OrderBase):
    items: List[OrderItemCreate]
class OrderUpdate(BaseModel):
    status: Optional[str] = None
    total_amount: Optional[float] = None
class OrderResponse(OrderBase):
    id: int
    order_date: datetime
    items: List[OrderItemResponse]

    model_config = ConfigDict(from_attributes=True)