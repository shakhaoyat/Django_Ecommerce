# API Testing Guide

This guide provides step-by-step instructions for testing all API endpoints.

## Prerequisites

1. Server must be running: `python manage.py runserver`
2. Sample data has been populated: `python populate_data.py`

## Test Credentials

- **Admin User**: username=`admin`, password=`admin123`
- **Customer User**: username=`customer`, password=`customer123`

---

## 1. Authentication Tests

### 1.1 Register a New User

**Request:**
```bash
POST http://127.0.0.1:8000/api/auth/register/
Content-Type: application/json

{
  "username": "testuser",
  "email": "test@example.com",
  "password": "TestPass123!",
  "password2": "TestPass123!"
}
```

**Expected Response:** 201 Created with user data and JWT tokens

### 1.2 Login as Customer

**Request:**
```bash
POST http://127.0.0.1:8000/api/auth/login/
Content-Type: application/json

{
  "username": "customer",
  "password": "customer123"
}
```

**Expected Response:** 200 OK with user data and JWT tokens

**Save the `access` token for subsequent requests!**

### 1.3 Login as Admin

**Request:**
```bash
POST http://127.0.0.1:8000/api/auth/login/
Content-Type: application/json

{
  "username": "admin",
  "password": "admin123"
}
```

**Expected Response:** 200 OK with admin user data and JWT tokens

---

## 2. Product Tests

### 2.1 List All Products (Public - No Auth Required)

**Request:**
```bash
GET http://127.0.0.1:8000/api/products/
```

**Expected Response:** 200 OK with list of 8 products

### 2.2 Get Product Details (Public)

**Request:**
```bash
GET http://127.0.0.1:8000/api/products/1/
```

**Expected Response:** 200 OK with product details (Laptop)

### 2.3 Create Product (Admin Only)

**Request:**
```bash
POST http://127.0.0.1:8000/api/products/
Authorization: Bearer {admin_access_token}
Content-Type: application/json

{
  "name": "Gaming Chair",
  "description": "Ergonomic gaming chair with lumbar support",
  "price": "249.99",
  "stock": 12
}
```

**Expected Response:** 201 Created

**Test with customer token:** Should return 403 Forbidden

### 2.4 Update Product (Admin Only)

**Request:**
```bash
PATCH http://127.0.0.1:8000/api/products/1/
Authorization: Bearer {admin_access_token}
Content-Type: application/json

{
  "stock": 20
}
```

**Expected Response:** 200 OK with updated product

### 2.5 Delete Product (Admin Only)

**Request:**
```bash
DELETE http://127.0.0.1:8000/api/products/9/
Authorization: Bearer {admin_access_token}
```

**Expected Response:** 204 No Content

---

## 3. Cart Tests (Use Customer Token)

### 3.1 View Empty Cart

**Request:**
```bash
GET http://127.0.0.1:8000/api/cart/
Authorization: Bearer {customer_access_token}
```

**Expected Response:** 200 OK with empty cart (subtotal: 0)

### 3.2 Add Item to Cart

**Request:**
```bash
POST http://127.0.0.1:8000/api/cart/add_item/
Authorization: Bearer {customer_access_token}
Content-Type: application/json

{
  "product_id": 1,
  "quantity": 2
}
```

**Expected Response:** 201 Created with cart containing laptop (quantity: 2)

### 3.3 Add Another Item

**Request:**
```bash
POST http://127.0.0.1:8000/api/cart/add_item/
Authorization: Bearer {customer_access_token}
Content-Type: application/json

{
  "product_id": 2,
  "quantity": 3
}
```

**Expected Response:** 201 Created with updated cart

### 3.4 Add Same Item (Should Update Quantity)

**Request:**
```bash
POST http://127.0.0.1:8000/api/cart/add_item/
Authorization: Bearer {customer_access_token}
Content-Type: application/json

{
  "product_id": 1,
  "quantity": 1
}
```

**Expected Response:** 201 Created (laptop quantity should now be 3)

### 3.5 Test Stock Validation

**Request:**
```bash
POST http://127.0.0.1:8000/api/cart/add_item/
Authorization: Bearer {customer_access_token}
Content-Type: application/json

{
  "product_id": 1,
  "quantity": 100
}
```

**Expected Response:** 400 Bad Request with error message about insufficient stock

### 3.6 Update Cart Item Quantity

First, get cart to find item_id:
```bash
GET http://127.0.0.1:8000/api/cart/
Authorization: Bearer {customer_access_token}
```

Then update (replace `{item_id}` with actual ID from cart):
```bash
PATCH http://127.0.0.1:8000/api/cart/update_item/{item_id}/
Authorization: Bearer {customer_access_token}
Content-Type: application/json

{
  "quantity": 2
}
```

**Expected Response:** 200 OK with updated cart

### 3.7 Remove Item from Cart

**Request:**
```bash
DELETE http://127.0.0.1:8000/api/cart/remove_item/{item_id}/
Authorization: Bearer {customer_access_token}
```

**Expected Response:** 200 OK with updated cart

### 3.8 View Cart with Subtotal

**Request:**
```bash
GET http://127.0.0.1:8000/api/cart/
Authorization: Bearer {customer_access_token}
```

**Expected Response:** 200 OK with cart items and calculated subtotal

---

## 4. Order Tests (Use Customer Token)

### 4.1 Place Order from Cart

**Prerequisites:** Cart must have items (add items using section 3.2-3.3)

**Request:**
```bash
POST http://127.0.0.1:8000/api/orders/place_order/
Authorization: Bearer {customer_access_token}
```

**Expected Response:** 201 Created with:
- Auto-generated invoice number (format: INV-YYYYMMDD-XXXXXXXX)
- Order details with items
- Product stock should be deducted
- Cart should be empty

### 4.2 Verify Stock Deduction

**Request:**
```bash
GET http://127.0.0.1:8000/api/products/1/
```

**Expected Response:** Stock should be reduced by the quantity ordered

### 4.3 Verify Cart is Cleared

**Request:**
```bash
GET http://127.0.0.1:8000/api/cart/
Authorization: Bearer {customer_access_token}
```

**Expected Response:** Empty cart

### 4.4 Test Order with Empty Cart

**Request:**
```bash
POST http://127.0.0.1:8000/api/orders/place_order/
Authorization: Bearer {customer_access_token}
```

**Expected Response:** 400 Bad Request with error "Cart is empty. Cannot place order."

### 4.5 View Order History

**Request:**
```bash
GET http://127.0.0.1:8000/api/orders/
Authorization: Bearer {customer_access_token}
```

**Expected Response:** 200 OK with list of all orders for the customer

### 4.6 View Order Details

**Request:**
```bash
GET http://127.0.0.1:8000/api/orders/{order_id}/
Authorization: Bearer {customer_access_token}
```

**Expected Response:** 200 OK with detailed order information including:
- Invoice number
- Order items with product name and price at time of order
- Total amount
- Status
- Timestamps

---

## 5. Error Handling Tests

### 5.1 Test Invalid Credentials

**Request:**
```bash
POST http://127.0.0.1:8000/api/auth/login/
Content-Type: application/json

{
  "username": "wronguser",
  "password": "wrongpass"
}
```

**Expected Response:** 401 Unauthorized

### 5.2 Test Unauthorized Access

**Request:**
```bash
POST http://127.0.0.1:8000/api/products/
Content-Type: application/json

{
  "name": "Test Product",
  "price": "99.99"
}
```

**Expected Response:** 401 Unauthorized (no authentication header)

### 5.3 Test Non-Admin Creating Product

**Request:**
```bash
POST http://127.0.0.1:8000/api/products/
Authorization: Bearer {customer_access_token}
Content-Type: application/json

{
  "name": "Test Product",
  "description": "Test",
  "price": "99.99",
  "stock": 10
}
```

**Expected Response:** 403 Forbidden

### 5.4 Test Invalid Product Data

**Request:**
```bash
POST http://127.0.0.1:8000/api/products/
Authorization: Bearer {admin_access_token}
Content-Type: application/json

{
  "name": "Test Product",
  "price": "-10.00",
  "stock": -5
}
```

**Expected Response:** 400 Bad Request with validation errors

### 5.5 Test Ordering with Insufficient Stock

1. Add item to cart with max quantity
2. Login as admin and reduce stock
3. Try to place order

**Expected Response:** 400 Bad Request with stock error

---

## 6. Complete User Journey Test

### Scenario: Customer browses, adds items, and places order

1. **Browse products** (no auth):
   ```
   GET /api/products/
   ```

2. **Register account**:
   ```
   POST /api/auth/register/
   ```

3. **Login**:
   ```
   POST /api/auth/login/
   ```

4. **Add items to cart**:
   ```
   POST /api/cart/add_item/ (product_id: 1, quantity: 2)
   POST /api/cart/add_item/ (product_id: 7, quantity: 1)
   ```

5. **View cart**:
   ```
   GET /api/cart/
   ```

6. **Update quantity**:
   ```
   PATCH /api/cart/update_item/{item_id}/ (quantity: 1)
   ```

7. **Place order**:
   ```
   POST /api/orders/place_order/
   ```

8. **View order history**:
   ```
   GET /api/orders/
   ```

9. **View specific order**:
   ```
   GET /api/orders/{order_id}/
   ```

---

## Testing Tools

### Using cURL (Command Line)

```bash
# Store token in variable
$TOKEN = "your_access_token_here"

# Make authenticated request
curl -X GET http://127.0.0.1:8000/api/cart/ `
  -H "Authorization: Bearer $TOKEN"
```

### Using Postman

1. Import collection or create requests manually
2. Set environment variable for `access_token`
3. Use `{{access_token}}` in Authorization header
4. Test each endpoint

### Using Python requests

```python
import requests

# Login
response = requests.post('http://127.0.0.1:8000/api/auth/login/', json={
    'username': 'customer',
    'password': 'customer123'
})
token = response.json()['access']

# Use token
headers = {'Authorization': f'Bearer {token}'}
cart = requests.get('http://127.0.0.1:8000/api/cart/', headers=headers)
print(cart.json())
```

---

## Success Criteria

✅ All authentication endpoints work correctly
✅ Products can be created/updated/deleted by admin only
✅ Products can be viewed by anyone (public access)
✅ Cart operations work with proper stock validation
✅ Orders are placed successfully with invoice generation
✅ Stock is deducted on order placement
✅ Cart is cleared after order
✅ Order history is accessible
✅ All error responses are appropriate
✅ JWT authentication is enforced where required

---

## Common Issues

**Issue:** "No module named 'pkg_resources'"
**Solution:** Run `pip install setuptools`

**Issue:** "Authentication credentials were not provided"
**Solution:** Include `Authorization: Bearer {token}` header

**Issue:** "Insufficient stock"
**Solution:** Check product stock before adding to cart

**Issue:** "User is not admin"
**Solution:** Set `is_admin=True` for user in Django admin or use admin account
