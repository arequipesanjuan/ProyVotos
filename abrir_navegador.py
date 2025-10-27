#!/usr/bin/env python
import webbrowser
import time
import urllib.request

print("🔍 Verificando servidor Django...")

# Verificar que el servidor esté funcionando
try:
    response = urllib.request.urlopen('http://127.0.0.1:8080/', timeout=5)
    print("✅ Servidor Django funcionando correctamente")
    print(f"Status: {response.getcode()}")
    
    # Abrir navegador
    print("🌐 Abriendo navegador web...")
    webbrowser.open('http://127.0.0.1:8080/')
    print("✅ Navegador abierto en http://127.0.0.1:8080/")
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("El servidor Django no está funcionando en el puerto 8080")
    print("Asegúrate de que el servidor esté iniciado con:")
    print("python manage.py runserver 127.0.0.1:8080")