#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'plataforma_electoral.settings')
django.setup()

from apps.usuarios.models import Usuario

# Create superuser
if not Usuario.objects.filter(username='admin').exists():
    Usuario.objects.create_superuser(
        username='admin',
        email='admin@plataforma.com',
        password='admin123',
        first_name='Administrador',
        last_name='Sistema',
        rol='sistemas'
    )
    print("Superuser created successfully!")
else:
    print("Superuser already exists!")