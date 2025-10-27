#!/usr/bin/env python
"""
Servidor simple para verificar que Django funciona
"""
import os
import sys
import django
from django.core.management import execute_from_command_line

if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'plataforma_electoral.settings')
    
    print("🚀 Iniciando servidor Django...")
    print("📍 URL: http://127.0.0.1:8000/")
    print("🔑 Admin: http://127.0.0.1:8000/admin/")
    print("👤 Usuario: admin | Contraseña: admin123")
    print("⏹️  Para detener: Ctrl+C")
    print("-" * 50)
    
    try:
        execute_from_command_line(['manage.py', 'runserver', '127.0.0.1:8000', '--noreload'])
    except KeyboardInterrupt:
        print("\n🛑 Servidor detenido")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)