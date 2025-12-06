"""
Quick test script to verify API endpoints are working
Run with: python test_api.py
"""
import requests
import json


BASE_URL = "http://127.0.0.1:8000/api"


def print_response(name, response):
    """Helper function to print formatted response"""
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")


def test_api():
    print("\n" + "="*60)
    print("TESTING MINI E-COMMERCE API")
    print("="*60)
    
    # Test 1: List products (public)
    print("\n1. Testing Public Product List...")
    response = requests.get(f"{BASE_URL}/products/")
    print_response("GET /api/products/ (Public)", response)
    assert response.status_code == 200, "Product list should be accessible"
    
    # Test 2: Login as customer
    print("\n2. Testing Customer Login...")
    response = requests.post(f"{BASE_URL}/auth/login/", json={
        "username": "customer",
        "password": "customer123"
    })
    print_response("POST /api/auth/login/", response)
    assert response.status_code == 200, "Login should succeed"
    customer_token = response.json().get('access')
    
    # Test 3: View cart (authenticated)
    print("\n3. Testing View Cart...")
    headers = {"Authorization": f"Bearer {customer_token}"}
    response = requests.get(f"{BASE_URL}/cart/", headers=headers)
    print_response("GET /api/cart/", response)
    assert response.status_code == 200, "Cart should be accessible"
    
    # Test 4: Add item to cart
    print("\n4. Testing Add to Cart...")
    response = requests.post(
        f"{BASE_URL}/cart/add_item/",
        headers=headers,
        json={"product_id": 1, "quantity": 2}
    )
    print_response("POST /api/cart/add_item/", response)
    assert response.status_code == 201, "Item should be added to cart"
    
    # Test 5: View updated cart
    print("\n5. Testing Updated Cart...")
    response = requests.get(f"{BASE_URL}/cart/", headers=headers)
    print_response("GET /api/cart/ (with items)", response)
    assert response.status_code == 200, "Cart should show items"
    
    # Test 6: Place order
    print("\n6. Testing Place Order...")
    response = requests.post(f"{BASE_URL}/orders/place_order/", headers=headers)
    print_response("POST /api/orders/place_order/", response)
    assert response.status_code == 201, "Order should be placed"
    
    # Test 7: View order history
    print("\n7. Testing Order History...")
    response = requests.get(f"{BASE_URL}/orders/", headers=headers)
    print_response("GET /api/orders/", response)
    assert response.status_code == 200, "Order history should be accessible"
    
    # Test 8: Login as admin
    print("\n8. Testing Admin Login...")
    response = requests.post(f"{BASE_URL}/auth/login/", json={
        "username": "admin",
        "password": "admin123"
    })
    print_response("POST /api/auth/login/ (Admin)", response)
    assert response.status_code == 200, "Admin login should succeed"
    admin_token = response.json().get('access')
    
    # Test 9: Create product (admin only)
    print("\n9. Testing Create Product (Admin)...")
    admin_headers = {"Authorization": f"Bearer {admin_token}"}
    response = requests.post(
        f"{BASE_URL}/products/",
        headers=admin_headers,
        json={
            "name": "Test Product",
            "description": "This is a test product",
            "price": "99.99",
            "stock": 5
        }
    )
    print_response("POST /api/products/ (Admin)", response)
    assert response.status_code == 201, "Admin should be able to create product"
    
    # Test 10: Try to create product as customer (should fail)
    print("\n10. Testing Create Product as Customer (Should Fail)...")
    response = requests.post(
        f"{BASE_URL}/products/",
        headers=headers,  # Using customer token
        json={
            "name": "Unauthorized Product",
            "description": "This should fail",
            "price": "99.99",
            "stock": 5
        }
    )
    print_response("POST /api/products/ (Customer - Should Fail)", response)
    assert response.status_code == 403, "Customer should not be able to create product"
    
    print("\n" + "="*60)
    print("ALL TESTS PASSED! ✓")
    print("="*60)
    print("\nThe API is working correctly!")
    print("\nYou can now:")
    print("  1. Access the API at: http://127.0.0.1:8000/api/")
    print("  2. Use the Postman collection: Postman_Collection.json")
    print("  3. Read the testing guide: API_TESTING_GUIDE.md")
    print("  4. Access admin panel at: http://127.0.0.1:8000/admin/")


if __name__ == '__main__':
    try:
        test_api()
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Cannot connect to server")
        print("Please make sure the server is running: python manage.py runserver")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
