import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_api.settings')
django.setup()

from accounts.models import User

# Get or create admin user
user, created = User.objects.get_or_create(
    username='admin@gmail.com',
    defaults={'email': 'admin@gmail.com'}
)

# Set password and admin permissions
user.set_password('1234')
user.is_admin = True
user.is_staff = True
user.is_superuser = True
user.is_active = True
user.email = 'admin@gmail.com'
user.save()

print("=" * 50)
print("✓ Admin user configured successfully!")
print("=" * 50)
print(f"Username: admin@gmail.com")
print(f"Password: 1234")
print(f"Email: admin@gmail.com")
print(f"is_admin: {user.is_admin}")
print(f"is_staff: {user.is_staff}")
print(f"is_superuser: {user.is_superuser}")
print("=" * 50)
print("\nYou can now login with these credentials!")
