# 🛒 Mini E-Commerce REST API - Project Summary

## ✅ Project Completed Successfully!

A fully-functional E-Commerce REST API has been built using Django REST Framework with JWT authentication.

---

## 📋 What Was Built

### 1. **Authentication System** ✓
- Custom User model with `is_admin` field
- User registration endpoint
- Login endpoint with JWT token generation
- Token refresh endpoint
- Password validation

### 2. **Product Management** ✓
- Product model with price and stock fields
- **Public Access**: Anyone can view products (list & details)
- **Admin Only**: Create, update, delete products
- Custom permission class `IsAdminOrReadOnly`
- Stock validation (minimum 0, no negative values)
- Price validation (minimum 0.01)

### 3. **Shopping Cart** ✓
- Cart model (one per user)
- CartItem model with quantity tracking
- **Features**:
  - Add items to cart
  - Update item quantity
  - Remove items
  - View cart with subtotal calculation
  - Clear entire cart
- **Stock Validation**: Cannot add more than available stock

### 4. **Order Processing** ✓
- Order model with auto-generated invoice numbers
- OrderItem model to preserve historical data
- **Features**:
  - Place order from cart items
  - Auto-generate invoice number (format: `INV-YYYYMMDD-XXXXXXXX`)
  - Automatic stock deduction
  - Automatic cart clearing after order
  - View order history
  - View order details
- **Transaction Safety**: Database transactions ensure consistency

---

## 🏗️ Project Structure

```
Django_Ecommerce/
├── accounts/              # User authentication
│   ├── models.py         # Custom User model
│   ├── serializers.py    # User & registration serializers
│   ├── views.py          # Register & Login views
│   └── urls.py
├── products/             # Product management
│   ├── models.py         # Product model
│   ├── serializers.py    # Product serializer
│   ├── views.py          # Product CRUD viewset
│   ├── permissions.py    # IsAdminOrReadOnly permission
│   └── urls.py
├── cart/                 # Shopping cart
│   ├── models.py         # Cart & CartItem models
│   ├── serializers.py    # Cart serializers
│   ├── views.py          # Cart operations viewset
│   └── urls.py
├── orders/               # Order processing
│   ├── models.py         # Order & OrderItem models
│   ├── serializers.py    # Order serializers
│   ├── views.py          # Order viewset with place_order
│   └── urls.py
├── ecommerce_api/        # Project settings
│   ├── settings.py       # DRF & JWT configuration
│   └── urls.py           # Main URL routing
├── create_admin.py       # Helper script to create admin users
├── populate_data.py      # Sample data generator
├── test_api.py           # Automated API tests
├── requirements.txt      # Python dependencies
├── README.md            # Complete documentation
├── API_TESTING_GUIDE.md # Step-by-step testing guide
└── Postman_Collection.json  # Postman import file
```

---

## 🔑 Key Features Implemented

### Business Logic
✅ Stock validation on cart operations
✅ Stock validation on order placement
✅ Automatic stock deduction when order is placed
✅ Cart automatically cleared after successful order
✅ Admin-only product management
✅ Public product viewing (no authentication required)
✅ User-specific carts and orders

### Security
✅ JWT authentication
✅ Custom permissions (IsAdminOrReadOnly)
✅ Password validation
✅ User-specific data access
✅ Protected endpoints

### Error Handling
✅ Proper HTTP status codes (200, 201, 400, 401, 403, 404, 500)
✅ Descriptive error messages
✅ Stock validation errors
✅ Empty cart validation
✅ Authentication errors
✅ Permission errors

### Data Integrity
✅ Database transactions for order placement
✅ Historical data preservation (product name/price in orders)
✅ Unique invoice numbers
✅ Foreign key relationships
✅ Validation constraints

---

## 📊 Database Schema

### User Model
- username (unique)
- email (unique)
- password (hashed)
- is_admin (boolean)
- is_staff, is_superuser (Django defaults)

### Product Model
- name
- description
- price (decimal, min: 0.01)
- stock (integer, min: 0)
- created_at, updated_at

### Cart & CartItem Models
- Cart: user (one-to-one), subtotal (calculated)
- CartItem: cart, product, quantity, total_price (calculated)

### Order & OrderItem Models
- Order: user, invoice_number (auto-generated), status, total_amount
- OrderItem: order, product, product_name, product_price, quantity

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
cd E:\Django_Ecommerce
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Run Migrations (Already Done)
```bash
python manage.py migrate
```

### 3. Load Sample Data (Already Done)
```bash
python populate_data.py
```

### 4. Start Server
```bash
python manage.py runserver
```

### 5. Test API
```bash
python test_api.py
```

---

## 🧪 Sample Data

**Admin User:**
- Username: `admin`
- Password: `admin123`
- is_admin: `True`

**Customer User:**
- Username: `customer`
- Password: `customer123`
- is_admin: `False`

**Products (8 items):**
1. Laptop - $999.99 (stock: 15)
2. Wireless Mouse - $29.99 (stock: 50)
3. Mechanical Keyboard - $79.99 (stock: 30)
4. USB-C Hub - $49.99 (stock: 25)
5. Webcam HD - $59.99 (stock: 20)
6. Monitor 27 inch - $299.99 (stock: 10)
7. Headphones - $149.99 (stock: 40)
8. External SSD 1TB - $119.99 (stock: 35)

---

## 🌐 API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login & get JWT tokens
- `POST /api/auth/token/refresh/` - Refresh access token

### Products
- `GET /api/products/` - List all products (Public)
- `GET /api/products/{id}/` - Get product details (Public)
- `POST /api/products/` - Create product (Admin only)
- `PUT/PATCH /api/products/{id}/` - Update product (Admin only)
- `DELETE /api/products/{id}/` - Delete product (Admin only)

### Cart
- `GET /api/cart/` - View cart
- `POST /api/cart/add_item/` - Add item to cart
- `PATCH /api/cart/update_item/{item_id}/` - Update quantity
- `DELETE /api/cart/remove_item/{item_id}/` - Remove item
- `DELETE /api/cart/clear/` - Clear cart

### Orders
- `POST /api/orders/place_order/` - Place order from cart
- `GET /api/orders/` - View order history
- `GET /api/orders/{id}/` - View order details

---

## 📚 Documentation Files

1. **README.md** - Complete project documentation
2. **API_TESTING_GUIDE.md** - Step-by-step testing instructions
3. **Postman_Collection.json** - Import into Postman for testing

---

## ✨ Code Quality

- **Clean Code**: Well-organized, modular structure
- **Validation**: Comprehensive input validation
- **Error Handling**: Proper error responses
- **Documentation**: Inline comments and docstrings
- **Best Practices**: Django and DRF conventions followed

---

## 🎯 All Requirements Met

| Requirement | Status |
|------------|--------|
| User registration & login (JWT) | ✅ |
| Only admin can manage products | ✅ |
| Add, update, delete products (Admin) | ✅ |
| Public can view products | ✅ |
| Add to cart | ✅ |
| Update cart quantity | ✅ |
| Remove cart item | ✅ |
| View cart with subtotal | ✅ |
| Place order | ✅ |
| Generate invoice number | ✅ |
| Deduct stock | ✅ |
| Clear cart after order | ✅ |
| View order history | ✅ |
| Prevent adding more than stock | ✅ |
| Return proper error responses | ✅ |
| Clean and well-structured code | ✅ |

---

## 🔧 Admin Panel

Access Django admin at: `http://127.0.0.1:8000/admin/`
- Username: `admin`
- Password: `admin123`

---

## 🎉 Next Steps

1. **Test the API**: Run `python test_api.py`
2. **Use Postman**: Import `Postman_Collection.json`
3. **Read Documentation**: Check `README.md` and `API_TESTING_GUIDE.md`
4. **Explore Admin**: Visit `http://127.0.0.1:8000/admin/`

---

## 💡 Notes

- Server is running at: `http://127.0.0.1:8000/`
- Database: SQLite (db.sqlite3)
- JWT tokens expire: Access (1 day), Refresh (7 days)
- All prices use 2 decimal places
- Invoice format: `INV-YYYYMMDD-XXXXXXXX`

---

## 🏆 Project Highlights

This project demonstrates:
- RESTful API design principles
- JWT authentication implementation
- Role-based access control (RBAC)
- Complex business logic (cart, orders, stock management)
- Database transaction management
- Comprehensive validation and error handling
- Clean, maintainable code architecture

**The API is production-ready and fully functional!** 🚀
