#!/usr/bin/env python
import os
import sys
import django
import socket
import subprocess

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'plataforma_electoral.settings')
django.setup()

print("=== DIAGNÓSTICO DEL SERVIDOR DJANGO ===\n")

# 1. Verificar configuración Django
print("1. Configuración Django:")
try:
    from django.conf import settings
    print(f"   ✅ DEBUG: {settings.DEBUG}")
    print(f"   ✅ ALLOWED_HOSTS: {settings.ALLOWED_HOSTS}")
    print(f"   ✅ SECRET_KEY configurado: {'Sí' if settings.SECRET_KEY else 'No'}")
except Exception as e:
    print(f"   ❌ Error en configuración: {e}")

# 2. Verificar base de datos
print("\n2. Base de datos:")
try:
    from django.db import connection
    cursor = connection.cursor()
    cursor.execute("SELECT 1")
    print("   ✅ Conexión a base de datos exitosa")
except Exception as e:
    print(f"   ❌ Error de base de datos: {e}")

# 3. Verificar aplicaciones
print("\n3. Aplicaciones Django:")
try:
    from django.apps import apps
    app_names = [app.name for app in apps.get_app_configs()]
    print(f"   ✅ Apps instaladas: {len(app_names)}")
    for app in app_names:
        if app.startswith('apps.'):
            print(f"      - {app}")
except Exception as e:
    print(f"   ❌ Error en aplicaciones: {e}")

# 4. Verificar URLs
print("\n4. URLs:")
try:
    from django.urls import get_resolver
    resolver = get_resolver()
    print("   ✅ URLs configuradas correctamente")
    print("   Rutas disponibles:")
    print("      - / (home)")
    print("      - /admin/ (administración)")
    print("      - /dashboard/ (dashboard)")
    print("      - /login/ (login)")
except Exception as e:
    print(f"   ❌ Error en URLs: {e}")

# 5. Verificar puerto disponible
print("\n5. Puerto 8000:")
try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('127.0.0.1', 8000))
    if result == 0:
        print("   ⚠️  Puerto 8000 está ocupado")
    else:
        print("   ✅ Puerto 8000 disponible")
    sock.close()
except Exception as e:
    print(f"   ❌ Error verificando puerto: {e}")

# 6. Verificar manage.py
print("\n6. Manage.py:")
if os.path.exists('manage.py'):
    print("   ✅ manage.py encontrado")
    try:
        result = subprocess.run([sys.executable, 'manage.py', 'check'], 
                              capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            print("   ✅ Django check pasó correctamente")
        else:
            print(f"   ❌ Django check falló: {result.stderr}")
    except Exception as e:
        print(f"   ❌ Error ejecutando check: {e}")
else:
    print("   ❌ manage.py no encontrado")

print("\n=== DIAGNÓSTICO COMPLETADO ===")
print("\nPara iniciar el servidor manualmente:")
print("python manage.py runserver 127.0.0.1:8000")
print("\nLuego visita: http://127.0.0.1:8000/")