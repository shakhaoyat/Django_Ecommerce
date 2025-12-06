# Mini E-Commerce REST API

A fully-featured E-Commerce REST API built with Django REST Framework and JWT authentication.

## Features

- **User Authentication**: Registration and login with JWT tokens
- **Product Management**: Admin-only CRUD operations for products
- **Shopping Cart**: Add, update, remove items with stock validation
- **Order Processing**: Place orders with automatic invoice generation and stock deduction
- **Order History**: View past orders with detailed information

## Tech Stack

- Python 3.x
- Django 4.2.7
- Django REST Framework 3.14.0
- djangorestframework-simplejwt 5.3.0
- SQLite (default database)

## Installation

### 1. Clone the repository
```bash
cd e:\Django_Ecommerce
```

### 2. Create and activate virtual environment
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows PowerShell
# OR
source venv/bin/activate  # Linux/Mac
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
Copy-Item .env.example .env  # Windows
# OR
cp .env.example .env  # Linux/Mac
```

Edit `.env` and add your secret key (optional, a default is provided).

### 5. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create superuser (admin)
```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 7. Mark user as admin
```bash
python manage.py shell
```

Then run:
```python
from accounts.models import User
user = User.objects.get(username='your_admin_username')
user.is_admin = True
user.save()
exit()
```

### 8. Run the development server
```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`

## API Endpoints

### Base URL
```
http://127.0.0.1:8000/api/
```

### Authentication Endpoints

#### Register a new user
```
POST /api/auth/register/
```
**Request Body:**
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "SecurePass123!",
  "password2": "SecurePass123!"
}
```

**Response (201 Created):**
```json
{
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "is_admin": false
  },
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "message": "User registered successfully"
}
```

#### Login
```
POST /api/auth/login/
```
**Request Body:**
```json
{
  "username": "john_doe",
  "password": "SecurePass123!"
}
```

**Response (200 OK):**
```json
{
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "is_admin": false
  },
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "message": "Login successful"
}
```

#### Refresh Token
```
POST /api/auth/token/refresh/
```
**Request Body:**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

---

### Product Endpoints

#### List all products (Public)
```
GET /api/products/
```
**Response:**
```json
[
  {
    "id": 1,
    "name": "Laptop",
    "description": "High-performance laptop",
    "price": "999.99",
    "stock": 10,
    "created_at": "2025-12-06T10:00:00Z",
    "updated_at": "2025-12-06T10:00:00Z"
  }
]
```

#### Get product details (Public)
```
GET /api/products/{id}/
```

#### Create product (Admin only)
```
POST /api/products/
Authorization: Bearer {access_token}
```
**Request Body:**
```json
{
  "name": "Laptop",
  "description": "High-performance laptop",
  "price": "999.99",
  "stock": 10
}
```

#### Update product (Admin only)
```
PUT /api/products/{id}/
PATCH /api/products/{id}/
Authorization: Bearer {access_token}
```

#### Delete product (Admin only)
```
DELETE /api/products/{id}/
Authorization: Bearer {access_token}
```

---

### Cart Endpoints

All cart endpoints require authentication.

#### View cart
```
GET /api/cart/
Authorization: Bearer {access_token}
```
**Response:**
```json
{
  "id": 1,
  "items": [
    {
      "id": 1,
      "product": {
        "id": 1,
        "name": "Laptop",
        "description": "High-performance laptop",
        "price": "999.99",
        "stock": 10
      },
      "quantity": 2,
      "total_price": "1999.98",
      "added_at": "2025-12-06T10:00:00Z"
    }
  ],
  "subtotal": "1999.98",
  "total_items": 1,
  "created_at": "2025-12-06T10:00:00Z",
  "updated_at": "2025-12-06T10:00:00Z"
}
```

#### Add item to cart
```
POST /api/cart/add_item/
Authorization: Bearer {access_token}
```
**Request Body:**
```json
{
  "product_id": 1,
  "quantity": 2
}
```

**Error Response (400 Bad Request) - Insufficient stock:**
```json
{
  "error": "Insufficient stock. Only 5 items available."
}
```

#### Update cart item quantity
```
PATCH /api/cart/update_item/{item_id}/
Authorization: Bearer {access_token}
```
**Request Body:**
```json
{
  "quantity": 3
}
```

#### Remove item from cart
```
DELETE /api/cart/remove_item/{item_id}/
Authorization: Bearer {access_token}
```

#### Clear cart
```
DELETE /api/cart/clear/
Authorization: Bearer {access_token}
```

---

### Order Endpoints

All order endpoints require authentication.

#### Place order
```
POST /api/orders/place_order/
Authorization: Bearer {access_token}
```
**Response (201 Created):**
```json
{
  "message": "Order placed successfully",
  "order": {
    "id": 1,
    "invoice_number": "INV-20251206-A1B2C3D4",
    "user": "john_doe",
    "status": "pending",
    "total_amount": "1999.98",
    "items": [
      {
        "id": 1,
        "product_name": "Laptop",
        "product_price": "999.99",
        "quantity": 2,
        "total_price": "1999.98"
      }
    ],
    "created_at": "2025-12-06T10:00:00Z",
    "updated_at": "2025-12-06T10:00:00Z"
  }
}
```

**Error Response (400 Bad Request) - Empty cart:**
```json
{
  "error": "Cart is empty. Cannot place order."
}
```

**Error Response (400 Bad Request) - Insufficient stock:**
```json
{
  "error": "Insufficient stock for Laptop. Only 5 available."
}
```

#### View order history
```
GET /api/orders/
Authorization: Bearer {access_token}
```
**Response:**
```json
{
  "total_orders": 2,
  "orders": [
    {
      "id": 1,
      "invoice_number": "INV-20251206-A1B2C3D4",
      "status": "pending",
      "total_amount": "1999.98",
      "items_count": 1,
      "created_at": "2025-12-06T10:00:00Z"
    }
  ]
}
```

#### View order details
```
GET /api/orders/{id}/
Authorization: Bearer {access_token}
```

---

## Authentication

Most endpoints require JWT authentication. Include the access token in the Authorization header:

```
Authorization: Bearer {access_token}
```

Access tokens expire after 1 day. Use the refresh token to get a new access token.

---

## Business Rules

1. **Stock Validation**: Cannot add more items to cart than available stock
2. **Admin Permissions**: Only users with `is_admin=True` can create, update, or delete products
3. **Public Access**: Anyone can view product list and details (no authentication required)
4. **Order Processing**:
   - Orders can only be placed from cart items
   - Stock is automatically deducted when order is placed
   - Cart is automatically cleared after successful order
   - Invoice number is auto-generated with format: `INV-YYYYMMDD-XXXXXXXX`
5. **Atomicity**: Order placement uses database transactions to ensure consistency
6. **Historical Data**: Order items store product name and price at the time of order

---

## Error Handling

The API returns appropriate HTTP status codes and error messages:

- **200 OK**: Successful GET, PATCH, DELETE
- **201 Created**: Successful POST
- **204 No Content**: Successful DELETE
- **400 Bad Request**: Validation errors or business rule violations
- **401 Unauthorized**: Missing or invalid authentication
- **403 Forbidden**: Insufficient permissions
- **404 Not Found**: Resource doesn't exist
- **500 Internal Server Error**: Server-side errors

---

## Admin Panel

Access the Django admin panel at:
```
http://127.0.0.1:8000/admin/
```

Use the superuser credentials you created during setup.

---

## Testing the API

You can test the API using:

1. **Postman**: Import the endpoints and test each functionality
2. **cURL**: Command-line testing
3. **Python requests**: Programmatic testing
4. **Django REST Framework Browsable API**: Visit endpoints in your browser

### Example: Testing with cURL

```bash
# Register
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","email":"test@example.com","password":"TestPass123!","password2":"TestPass123!"}'

# Login
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"TestPass123!"}'

# View products (public)
curl http://127.0.0.1:8000/api/products/

# Add to cart (authenticated)
curl -X POST http://127.0.0.1:8000/api/cart/add_item/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"product_id":1,"quantity":2}'
```

---

## Project Structure

```
Django_Ecommerce/
├── accounts/              # User authentication app
├── products/              # Product management app
├── cart/                  # Shopping cart app
├── orders/                # Order processing app
├── ecommerce_api/         # Main project settings
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables
└── README.md             # This file
```

---

## Development Notes

- Database: SQLite (for development)
- For production, switch to PostgreSQL or MySQL
- JWT tokens are stateless and stored client-side
- All timestamps are in UTC
- Decimal precision: 10 digits, 2 decimal places for prices

---

## License

This project is open-source and available for educational purposes.
