import requests
import time

def test_server():
    try:
        response = requests.get('http://127.0.0.1:8000/', timeout=5)
        print(f"✅ Servidor funcionando! Status: {response.status_code}")
        return True
    except requests.exceptions.ConnectionError:
        print("❌ No se puede conectar al servidor")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("Probando conexión al servidor Django...")
    time.sleep(2)  # Esperar un poco para que el servidor inicie
    test_server()