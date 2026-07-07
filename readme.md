# Advanced FastAPI SQL Project

## Project Description

The Advanced FastAPI SQL Project is a RESTful API application developed using FastAPI, SQLAlchemy, and MySQL. This project demonstrates authentication using JWT tokens, CRUD operations, product management, order management, transaction management, and image upload functionality.

---

## Technologies Used

- Python 3.x
- FastAPI
- SQLAlchemy
- MySQL
- JWT Authentication
- Pydantic
- Uvicorn
- Swagger UI

---

## Features

### Authentication
- User Registration
- User Login
- JWT Access Token
- Refresh Token
- Role-Based Authorization (Admin/User)

### User Module
- Create User
- Get User
- Get All Users
- Update User
- Delete User

### Category Module
- Create Category
- Get Category
- Get All Categories
- Update Category
- Delete Category

### Product Module
- Create Product
- Get Product
- Get All Products
- Update Product
- Delete Product
- Search Products
- Upload Product Image
- Delete Product Image

### Order Module
- Create Order
- Get Order
- Update Order
- Delete Order
- Order History

### Transaction Module
- Create Transaction
- Transaction History

---

## Project Structure

```
Advanced_FastAPI_Project/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── crud.py
├── auth.py
├── dependencies.py
├── routers/
│   ├── auth.py
│   ├── users.py
│   ├── categories.py
│   ├── products.py
│   ├── orders.py
│   └── transactions.py
│
├── uploads/
├── requirements.txt
├── README.md
└── database.sql
```

---

## Database Tables

- Users
- Categories
- Products
- Orders
- Order Items
- Transactions

---

## Installation

### Clone Repository

```bash
git clone <your-github-repository-link>
```

### Navigate

```bash
cd Advanced_FastAPI_Project
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Server

```bash
uvicorn main:app --reload
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## Authentication

This project uses JWT Authentication.

Login API generates

- Access Token
- Refresh Token

Use the Access Token to authorize protected APIs.

---

## Sample APIs

### Authentication

- POST /auth/register
- POST /auth/login
- POST /auth/refresh

### Users

- POST /users
- GET /users
- GET /users/{id}
- PUT /users/{id}
- DELETE /users/{id}

### Categories

- POST /categories
- GET /categories
- GET /categories/{id}
- PUT /categories/{id}
- DELETE /categories/{id}

### Products

- POST /products
- GET /products
- GET /products/{id}
- PUT /products/{id}
- DELETE /products/{id}
- GET /products/search
- POST /products/upload/{product_id}

### Orders

- POST /orders
- GET /orders/{order_id}
- PUT /orders/{order_id}
- DELETE /orders/{order_id}
- GET /orders/history/{user_id}

### Transactions

- POST /transactions
- GET /transactions/history



## Testing

All APIs were tested successfully using Swagger UI.
**K. Nikhil Sai**
Completed Successfully.
