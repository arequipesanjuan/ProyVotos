#!/usr/bin/env python
import os
import sys
import django
from django.core.management import execute_from_command_line

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'plataforma_electoral.settings')

print("🔧 Configurando Django...")
try:
    django.setup()
    print("✅ Django configurado correctamente")
except Exception as e:
    print(f"❌ Error configurando Django: {e}")
    sys.exit(1)

print("🔍 Verificando configuración...")
from django.conf import settings
print(f"DEBUG: {settings.DEBUG}")
print(f"ALLOWED_HOSTS: {settings.ALLOWED_HOSTS}")

print("🌐 Iniciando servidor en puerto 8080...")
print("📍 URL: http://127.0.0.1:8080/")
print("🛑 Para detener: Ctrl+C")
print("-" * 50)

try:
    execute_from_command_line(['manage.py', 'runserver', '127.0.0.1:8080', '--verbosity=2'])
except KeyboardInterrupt:
    print("\n🛑 Servidor detenido")
except Exception as e:
    print(f"\n❌ Error: {e}")
    sys.exit(1)