"""
Script to create a superuser and mark them as admin
Run with: python create_admin.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_api.settings')
django.setup()

from accounts.models import User


def create_admin():
    print("=== Create Admin User ===")
    username = input("Enter username: ")
    email = input("Enter email: ")
    password = input("Enter password: ")
    
    # Check if user already exists
    if User.objects.filter(username=username).exists():
        print(f"User '{username}' already exists!")
        user = User.objects.get(username=username)
        make_admin = input("Make this user an admin? (y/n): ")
        if make_admin.lower() == 'y':
            user.is_admin = True
            user.is_staff = True
            user.is_superuser = True
            user.save()
            print(f"User '{username}' is now an admin!")
        return
    
    # Create new user
    user = User.objects.create_superuser(
        username=username,
        email=email,
        password=password
    )
    user.is_admin = True
    user.save()
    
    print(f"\n✓ Admin user '{username}' created successfully!")
    print(f"  - Email: {email}")
    print(f"  - is_admin: True")
    print(f"  - is_staff: True")
    print(f"  - is_superuser: True")


if __name__ == '__main__':
    create_admin()
