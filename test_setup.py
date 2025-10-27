#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'plataforma_electoral.settings')
django.setup()

from apps.usuarios.models import Usuario
from apps.ubicaciones.models import Departamento, Municipio, Puesto, Mesa

print("=== Testing Django Setup ===")

# Test user model
users_count = Usuario.objects.count()
print(f"Users in database: {users_count}")

# Test if we can create a department
if not Departamento.objects.filter(codigo='TEST').exists():
    dept = Departamento.objects.create(
        codigo='TEST',
        nombre='Departamento de Prueba'
    )
    print(f"Created test department: {dept}")
else:
    print("Test department already exists")

print("=== Setup test completed successfully! ===")
print("\nNext steps:")
print("1. Run: python manage.py runserver")
print("2. Visit: http://127.0.0.1:8000/")
print("3. Login with: admin / admin123")