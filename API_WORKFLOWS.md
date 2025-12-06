# 🔄 API WORKFLOW DIAGRAMS

## User Journey Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                     E-COMMERCE API WORKFLOW                      │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ STEP 1: USER REGISTRATION & AUTHENTICATION                      │
└─────────────────────────────────────────────────────────────────┘

    User                          API                    Database
     │                             │                         │
     │──POST /api/auth/register/──>│                         │
     │  {username, email, pass}    │                         │
     │                             │──Create User──────────>│
     │                             │                         │
     │                             │<──User Created─────────│
     │<──201 Created──────────────│                         │
     │   {user, access, refresh}   │                         │
     │                             │                         │
     │──POST /api/auth/login/─────>│                         │
     │  {username, password}       │                         │
     │                             │──Authenticate────────>│
     │                             │<──User Valid──────────│
     │                             │──Generate JWT────────>│
     │<──200 OK───────────────────│                         │
     │   {access, refresh tokens}  │                         │


┌─────────────────────────────────────────────────────────────────┐
│ STEP 2: BROWSE PRODUCTS (PUBLIC ACCESS)                         │
└─────────────────────────────────────────────────────────────────┘

    User                          API                    Database
     │                             │                         │
     │──GET /api/products/────────>│                         │
     │  (No auth required)         │                         │
     │                             │──Query Products──────>│
     │                             │<──Product List────────│
     │<──200 OK───────────────────│                         │
     │   [products array]          │                         │
     │                             │                         │
     │──GET /api/products/1/──────>│                         │
     │                             │──Get Product #1──────>│
     │                             │<──Product Details─────│
     │<──200 OK───────────────────│                         │
     │   {product details}         │                         │


┌─────────────────────────────────────────────────────────────────┐
│ STEP 3: SHOPPING CART OPERATIONS                                │
└─────────────────────────────────────────────────────────────────┘

    User                          API                    Database
     │                             │                         │
     │──POST /api/cart/add_item/──>│                         │
     │  Bearer: {token}            │                         │
     │  {product_id: 1, qty: 2}    │                         │
     │                             │──Verify Auth─────────>│
     │                             │──Check Stock─────────>│
     │                             │<──Stock: 15───────────│
     │                             │──Get/Create Cart─────>│
     │                             │──Add CartItem────────>│
     │<──201 Created──────────────│                         │
     │   {cart with items}         │                         │
     │                             │                         │
     │──GET /api/cart/────────────>│                         │
     │  Bearer: {token}            │                         │
     │                             │──Get Cart────────────>│
     │                             │<──Cart + Items────────│
     │<──200 OK───────────────────│                         │
     │   {cart, subtotal}          │                         │
     │                             │                         │
     │──PATCH /api/cart/          │                         │
     │       update_item/1/───────>│                         │
     │  {quantity: 3}              │                         │
     │                             │──Validate Stock──────>│
     │                             │──Update Item─────────>│
     │<──200 OK───────────────────│                         │


┌─────────────────────────────────────────────────────────────────┐
│ STEP 4: ORDER PLACEMENT (TRANSACTION)                           │
└─────────────────────────────────────────────────────────────────┘

    User                          API                    Database
     │                             │                         │
     │──POST /api/orders/         │                         │
     │       place_order/─────────>│                         │
     │  Bearer: {token}            │                         │
     │                             │                         │
     │                             │──BEGIN TRANSACTION────>│
     │                             │                         │
     │                             │──Get Cart Items──────>│
     │                             │<──Items List──────────│
     │                             │                         │
     │                             │──Validate Stock──────>│
     │                             │  (for each item)        │
     │                             │<──Stock OK────────────│
     │                             │                         │
     │                             │──Generate Invoice────>│
     │                             │  (INV-YYYYMMDD-UUID)    │
     │                             │                         │
     │                             │──Create Order────────>│
     │                             │                         │
     │                             │──Create OrderItems───>│
     │                             │  (preserve name/price)  │
     │                             │                         │
     │                             │──Deduct Stock────────>│
     │                             │  (Product.stock -= qty) │
     │                             │                         │
     │                             │──Clear Cart──────────>│
     │                             │                         │
     │                             │──COMMIT TRANSACTION──>│
     │                             │                         │
     │<──201 Created──────────────│                         │
     │   {order with invoice}      │                         │


┌─────────────────────────────────────────────────────────────────┐
│ STEP 5: ORDER HISTORY                                           │
└─────────────────────────────────────────────────────────────────┐

    User                          API                    Database
     │                             │                         │
     │──GET /api/orders/──────────>│                         │
     │  Bearer: {token}            │                         │
     │                             │──Get User Orders─────>│
     │                             │<──Orders List─────────│
     │<──200 OK───────────────────│                         │
     │   {total_orders, orders[]}  │                         │
     │                             │                         │
     │──GET /api/orders/1/────────>│                         │
     │                             │──Get Order Details───>│
     │                             │<──Order + Items───────│
     │<──200 OK───────────────────│                         │
     │   {order details}           │                         │
```

---

## Admin Operations Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                    ADMIN PRODUCT MANAGEMENT                      │
└─────────────────────────────────────────────────────────────────┘

    Admin                         API                    Database
     │                             │                         │
     │──POST /api/auth/login/─────>│                         │
     │  {username: admin}          │                         │
     │                             │──Check is_admin──────>│
     │<──200 OK───────────────────│                         │
     │   {access token}            │                         │
     │                             │                         │
     │──POST /api/products/───────>│                         │
     │  Bearer: {admin_token}      │                         │
     │  {name, desc, price, stock} │                         │
     │                             │──Verify is_admin─────>│
     │                             │──Create Product──────>│
     │<──201 Created──────────────│                         │
     │                             │                         │
     │──PATCH /api/products/1/────>│                         │
     │  {stock: 20}                │                         │
     │                             │──Verify is_admin─────>│
     │                             │──Update Product──────>│
     │<──200 OK───────────────────│                         │
     │                             │                         │
     │──DELETE /api/products/1/───>│                         │
     │                             │──Verify is_admin─────>│
     │                             │──Delete Product──────>│
     │<──204 No Content───────────│                         │
```

---

## Error Handling Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                    ERROR SCENARIOS                               │
└─────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────┐
│ Scenario 1: Insufficient Stock   │
└──────────────────────────────────┘

User → POST /api/cart/add_item/
       {product_id: 1, quantity: 100}
       
API  → Check product stock (stock: 15)
     → 100 > 15 ❌
     
User ← 400 Bad Request
       {"error": "Insufficient stock. Only 15 items available."}


┌──────────────────────────────────┐
│ Scenario 2: Unauthorized Access  │
└──────────────────────────────────┘

Customer → POST /api/products/
           Bearer: {customer_token}
           {name: "New Product"}
           
API      → Check is_admin = False ❌
         
Customer ← 403 Forbidden
           {"error": "You do not have permission..."}


┌──────────────────────────────────┐
│ Scenario 3: Empty Cart Order     │
└──────────────────────────────────┘

User → POST /api/orders/place_order/
       Bearer: {token}
       
API  → Get cart items
     → items.count() = 0 ❌
     
User ← 400 Bad Request
       {"error": "Cart is empty. Cannot place order."}


┌──────────────────────────────────┐
│ Scenario 4: Invalid Credentials  │
└──────────────────────────────────┘

User → POST /api/auth/login/
       {username: "wrong", password: "wrong"}
       
API  → authenticate() = None ❌
     
User ← 401 Unauthorized
       {"error": "Invalid credentials"}
```

---

## Data Flow Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                  SYSTEM ARCHITECTURE                             │
└─────────────────────────────────────────────────────────────────┘

┌─────────────┐
│   Client    │  (Browser, Postman, Mobile App)
└──────┬──────┘
       │ HTTP Requests
       │ (JSON + JWT Token)
       ▼
┌─────────────────────────────────────────────┐
│           Django REST Framework             │
│                                             │
│  ┌──────────────────────────────────────┐  │
│  │   Authentication Middleware          │  │
│  │   - JWT Token Validation             │  │
│  └──────────────────────────────────────┘  │
│                    │                        │
│                    ▼                        │
│  ┌──────────────────────────────────────┐  │
│  │   Permission Classes                 │  │
│  │   - IsAuthenticated                  │  │
│  │   - IsAdminOrReadOnly                │  │
│  └──────────────────────────────────────┘  │
│                    │                        │
│                    ▼                        │
│  ┌──────────────────────────────────────┐  │
│  │   ViewSets & API Views               │  │
│  │   - ProductViewSet                   │  │
│  │   - CartViewSet                      │  │
│  │   - OrderViewSet                     │  │
│  │   - RegisterView, LoginView          │  │
│  └──────────────────────────────────────┘  │
│                    │                        │
│                    ▼                        │
│  ┌──────────────────────────────────────┐  │
│  │   Serializers                        │  │
│  │   - Validation                       │  │
│  │   - Data Transformation              │  │
│  └──────────────────────────────────────┘  │
│                    │                        │
│                    ▼                        │
│  ┌──────────────────────────────────────┐  │
│  │   Business Logic Layer               │  │
│  │   - Stock Validation                 │  │
│  │   - Invoice Generation               │  │
│  │   - Subtotal Calculation             │  │
│  └──────────────────────────────────────┘  │
│                    │                        │
│                    ▼                        │
│  ┌──────────────────────────────────────┐  │
│  │   Models (ORM)                       │  │
│  │   - User                             │  │
│  │   - Product                          │  │
│  │   - Cart, CartItem                   │  │
│  │   - Order, OrderItem                 │  │
│  └──────────────────────────────────────┘  │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
         ┌─────────────────┐
         │   SQLite DB     │
         │   (db.sqlite3)  │
         └─────────────────┘
```

---

## Request-Response Cycle

```
┌─────────────────────────────────────────────────────────────────┐
│             TYPICAL REQUEST FLOW                                 │
└─────────────────────────────────────────────────────────────────┘

1. Client sends request:
   POST /api/cart/add_item/
   Headers: {Authorization: Bearer eyJ0eXAi...}
   Body: {product_id: 1, quantity: 2}

   ↓

2. Django URL Router:
   Match URL → CartViewSet.add_item()

   ↓

3. Authentication Middleware:
   Decode JWT → Identify User

   ↓

4. Permission Check:
   IsAuthenticated → ✓ User logged in

   ↓

5. ViewSet Method:
   add_item() called

   ↓

6. Serializer Validation:
   AddToCartSerializer
   - product_id exists? ✓
   - quantity >= 1? ✓

   ↓

7. Business Logic:
   - Get Product
   - Check stock (quantity <= product.stock)
   - Get or create Cart
   - Create/Update CartItem

   ↓

8. Database Operations:
   - Query: SELECT product WHERE id=1
   - Query: SELECT cart WHERE user_id=X
   - Query: INSERT/UPDATE cart_item

   ↓

9. Response Serialization:
   CartSerializer → JSON

   ↓

10. HTTP Response:
    201 Created
    {
      "message": "Item added to cart successfully",
      "cart": {...}
    }
```

---

## Authentication Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                  JWT AUTHENTICATION FLOW                         │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┐
│ User Login   │
└──────┬───────┘
       │
       ▼
┌─────────────────────────────┐
│ POST /api/auth/login/       │
│ {username, password}        │
└──────────┬──────────────────┘
           │
           ▼
┌─────────────────────────────┐
│ Django Authenticate         │
│ - Check username            │
│ - Verify password hash      │
└──────────┬──────────────────┘
           │
           ▼ (Success)
┌─────────────────────────────┐
│ Generate JWT Tokens         │
│ - Access Token (1 day)      │
│ - Refresh Token (7 days)    │
└──────────┬──────────────────┘
           │
           ▼
┌─────────────────────────────┐
│ Return to Client            │
│ {access, refresh, user}     │
└─────────────────────────────┘
           │
           ▼
┌─────────────────────────────┐
│ Client stores tokens        │
│ - LocalStorage/Cookie       │
└─────────────────────────────┘
           │
           ▼
┌─────────────────────────────┐
│ Subsequent Requests         │
│ Header: Bearer {access}     │
└─────────────────────────────┘
           │
           ▼
┌─────────────────────────────┐
│ JWT Middleware              │
│ - Decode token              │
│ - Validate signature        │
│ - Check expiration          │
└──────────┬──────────────────┘
           │
           ▼ (Valid)
┌─────────────────────────────┐
│ Request Processed           │
└─────────────────────────────┘
```

---

## Database Relationships

```
┌─────────────────────────────────────────────────────────────────┐
│                  ENTITY RELATIONSHIP DIAGRAM                     │
└─────────────────────────────────────────────────────────────────┘

         ┌──────────────┐
         │     User     │
         ├──────────────┤
         │ id (PK)      │
         │ username     │
         │ email        │
         │ password     │
         │ is_admin     │
         └──────┬───────┘
                │
                │ 1:1
                │
         ┌──────▼───────┐        ┌──────────────┐
         │     Cart     │        │   Product    │
         ├──────────────┤        ├──────────────┤
         │ id (PK)      │        │ id (PK)      │
         │ user_id (FK) │        │ name         │
         └──────┬───────┘        │ description  │
                │                │ price        │
                │ 1:M            │ stock        │
                │                └──────┬───────┘
         ┌──────▼───────┐              │
         │  CartItem    │              │
         ├──────────────┤              │
         │ id (PK)      │◄─────────────┘
         │ cart_id (FK) │        M:1
         │ product (FK) │
         │ quantity     │
         └──────────────┘


         ┌──────────────┐
         │     User     │
         └──────┬───────┘
                │
                │ 1:M
                │
         ┌──────▼───────┐        ┌──────────────┐
         │    Order     │        │   Product    │
         ├──────────────┤        └──────┬───────┘
         │ id (PK)      │               │
         │ user_id (FK) │               │
         │ invoice_no   │               │
         │ total_amount │               │
         └──────┬───────┘               │
                │                       │
                │ 1:M                   │ M:1
                │                       │
         ┌──────▼───────┐               │
         │  OrderItem   │◄──────────────┘
         ├──────────────┤
         │ id (PK)      │
         │ order_id(FK) │
         │ product (FK) │
         │ product_name │ ← Snapshot
         │ product_price│ ← Snapshot
         │ quantity     │
         └──────────────┘
```

This completes the comprehensive visual documentation of the API workflows!
