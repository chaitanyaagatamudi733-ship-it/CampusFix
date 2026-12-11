
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR / "campusfix"))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "campusfix.settings")

import django
django.setup()

from django.contrib.auth import get_user_model

username = os.getenv("DJANGO_SUPERUSER_USERNAME")
email = os.getenv("DJANGO_SUPERUSER_EMAIL")
password = os.getenv("DJANGO_SUPERUSER_PASSWORD")

if not all([username, email, password]):
    raise ValueError("Admin environment variables are missing.")

User = get_user_model()

if User.objects.filter(username=username).exists():
    print("Admin account already exists. No changes made.")
else:
    User.objects.create_superuser(
        username=username,
        email=email,
        password=password
    )
    print("Admin account created successfully.")
