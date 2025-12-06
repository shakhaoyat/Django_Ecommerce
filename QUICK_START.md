# 🚀 Quick Start Guide

Get the Mini E-Commerce API up and running in 5 minutes!

## Prerequisites

- Python 3.8+ installed
- PowerShell (Windows) or Terminal (Mac/Linux)

---

## Setup Steps

### 1. Navigate to Project Directory
```powershell
cd E:\Django_Ecommerce
```

### 2. Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Verify Installation (Optional)
```powershell
pip list
```
You should see Django, djangorestframework, and other packages listed.

### 4. Start the Server
```powershell
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
```

---

## Test the API

### Option 1: Automated Test Script (Recommended)

Open a new terminal window and run:
```powershell
cd E:\Django_Ecommerce
.\venv\Scripts\Activate.ps1
python test_api.py
```

This will run a series of tests and verify everything is working.

### Option 2: Manual Browser Test

1. Open your browser
2. Go to: `http://127.0.0.1:8000/api/products/`
3. You should see a list of 8 products in JSON format

### Option 3: Use Postman

1. Open Postman
2. Import the collection: `Postman_Collection.json`
3. Start testing endpoints!

---

## Login Credentials

### Admin Account
- **Username**: `admin`
- **Password**: `admin123`
- **Can**: Manage products, view all data

### Customer Account
- **Username**: `customer`
- **Password**: `customer123`
- **Can**: Shop, manage cart, place orders

---

## Common Endpoints to Try

### 1. Login (Get Access Token)
```
POST http://127.0.0.1:8000/api/auth/login/
Body: {"username": "customer", "password": "customer123"}
```

**Copy the `access` token from the response!**

### 2. View Products (No Auth Required)
```
GET http://127.0.0.1:8000/api/products/
```

### 3. View Cart (Requires Auth)
```
GET http://127.0.0.1:8000/api/cart/
Header: Authorization: Bearer YOUR_ACCESS_TOKEN
```

### 4. Add to Cart
```
POST http://127.0.0.1:8000/api/cart/add_item/
Header: Authorization: Bearer YOUR_ACCESS_TOKEN
Body: {"product_id": 1, "quantity": 2}
```

### 5. Place Order
```
POST http://127.0.0.1:8000/api/orders/place_order/
Header: Authorization: Bearer YOUR_ACCESS_TOKEN
```

---

## Access Admin Panel

1. Go to: `http://127.0.0.1:8000/admin/`
2. Login with admin credentials
3. Explore users, products, carts, and orders

---

## Project Files

- **README.md** - Full documentation
- **API_TESTING_GUIDE.md** - Detailed testing instructions
- **PROJECT_SUMMARY.md** - Project overview
- **Postman_Collection.json** - Postman collection

---

## Troubleshooting

### Server won't start?
```powershell
python manage.py runserver
```

### Database issues?
```powershell
python manage.py migrate
```

### Need fresh data?
```powershell
python populate_data.py
```

### Port already in use?
```powershell
python manage.py runserver 8080
```

---

## What to Do Next?

1. ✅ Test the API endpoints
2. ✅ Read the full documentation
3. ✅ Try creating a new user
4. ✅ Add products to cart and place an order
5. ✅ Check the admin panel

---

## Need Help?

- Check **README.md** for complete documentation
- See **API_TESTING_GUIDE.md** for step-by-step testing
- Review **PROJECT_SUMMARY.md** for architecture overview

---

**Happy Testing! 🎉**
