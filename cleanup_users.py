#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from django.contrib.auth.models import User
from iso27001.models import Evidence

# List all users
print("Current users:")
for user in User.objects.all():
    print(f"  - {user.username} (id: {user.id})")

# Get admin user
admin_user = User.objects.get(username='admin')

# Change all evidence to admin user
updated = Evidence.objects.filter(uploaded_by__isnull=False).update(uploaded_by=admin_user)
print(f"\nUpdated {updated} evidence records to admin user")

# Delete all other users except admin
deleted_count = 0
for user in User.objects.exclude(username='admin'):
    print(f"Deleting user: {user.username}")
    user.delete()
    deleted_count += 1

print(f"\nDeleted {deleted_count} other users")
print("\nRemaining users:")
for user in User.objects.all():
    print(f"  - {user.username}")
