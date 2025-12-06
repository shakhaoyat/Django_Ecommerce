"""
Script to populate the database with sample data for testing
Run with: python populate_data.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_api.settings')
django.setup()

from accounts.models import User
from products.models import Product


def populate_data():
    print("=== Populating Database with Sample Data ===\n")
    
    # Create sample admin user if not exists
    admin_username = "admin"
    if not User.objects.filter(username=admin_username).exists():
        admin = User.objects.create_superuser(
            username=admin_username,
            email="admin@ecommerce.com",
            password="admin123"
        )
        admin.is_admin = True
        admin.save()
        print(f"✓ Created admin user: {admin_username} (password: admin123)")
    else:
        print(f"✓ Admin user '{admin_username}' already exists")
    
    # Create sample regular user if not exists
    user_username = "customer"
    if not User.objects.filter(username=user_username).exists():
        user = User.objects.create_user(
            username=user_username,
            email="customer@example.com",
            password="customer123"
        )
        print(f"✓ Created customer user: {user_username} (password: customer123)")
    else:
        print(f"✓ Customer user '{user_username}' already exists")
    
    # Create sample products
    products_data = [
        {
            "name": "Laptop",
            "description": "High-performance laptop with 16GB RAM and 512GB SSD",
            "price": "999.99",
            "stock": 15
        },
        {
            "name": "Wireless Mouse",
            "description": "Ergonomic wireless mouse with 2.4GHz connectivity",
            "price": "29.99",
            "stock": 50
        },
        {
            "name": "Mechanical Keyboard",
            "description": "RGB mechanical keyboard with blue switches",
            "price": "79.99",
            "stock": 30
        },
        {
            "name": "USB-C Hub",
            "description": "7-in-1 USB-C hub with HDMI, USB 3.0, and SD card reader",
            "price": "49.99",
            "stock": 25
        },
        {
            "name": "Webcam HD",
            "description": "1080p HD webcam with built-in microphone",
            "price": "59.99",
            "stock": 20
        },
        {
            "name": "Monitor 27 inch",
            "description": "27-inch IPS monitor with 144Hz refresh rate",
            "price": "299.99",
            "stock": 10
        },
        {
            "name": "Headphones",
            "description": "Noise-cancelling wireless headphones",
            "price": "149.99",
            "stock": 40
        },
        {
            "name": "External SSD 1TB",
            "description": "Portable SSD with USB 3.1 Gen 2 interface",
            "price": "119.99",
            "stock": 35
        },
    ]
    
    created_count = 0
    for product_data in products_data:
        if not Product.objects.filter(name=product_data['name']).exists():
            Product.objects.create(**product_data)
            created_count += 1
            print(f"✓ Created product: {product_data['name']}")
    
    if created_count == 0:
        print("✓ All sample products already exist")
    
    print(f"\n=== Database populated successfully! ===")
    print(f"Total products: {Product.objects.count()}")
    print(f"Total users: {User.objects.count()}")
    print("\nYou can now test the API with:")
    print("  - Admin: username='admin', password='admin123'")
    print("  - Customer: username='customer', password='customer123'")


if __name__ == '__main__':
    populate_data()
