import os
import requests
from dotenv import load_dotenv

# Cargar las variables del archivo .env
load_dotenv()

# Obtener la API key
API_KEY = os.getenv("API_KEY")

def consultar_clima():
    print("=== CONSULTA DE CLIMA ===")
    ciudad = input("Ingresa la ciudad que quieres consultar: ").strip()

    if not ciudad:
        print("Por favor escribe el nombre de una ciudad.")
        return

    # Construir la URL con la API Key y la ciudad
    url = f"https://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"

    try:
        response = requests.get(url, timeout=8)
        datos = response.json()

        # Si la respuesta es exitosa (código 200)
        if response.status_code == 200:
            temp = datos["main"]["temp"]
            sensacion = datos["main"]["feels_like"]
            clima_desc = datos["weather"][0]["description"]
            humedad = datos["main"]["humidity"]

            print(f"\nClima en {datos['name']}, {datos['sys']['country']}:")
            print(f"- Temperatura actual: {temp} °C")
            print(f"- Sensación térmica: {sensacion} °C")
            print(f"- Condición: {clima_desc.capitalize()}")
            print(f"- Humedad: {humedad}%")

        # Manejo de errores específicos por código de estado HTTP
        elif response.status_code == 404:
            print(f"\nError (404): La ciudad '{ciudad}' no fue encontrada. Intenta de nuevo.")
        elif response.status_code == 401:
            print("\nError (401): API Key inválida o no activa todavía.")
        else:
            print(f"\nError {response.status_code}: {datos.get('message', 'Ocurrió un problema')}")

    # Captura de errores de conexión y timeout
    except requests.exceptions.Timeout:
        print("\nError: El servidor tardó demasiado en responder (Timeout).")
    except requests.exceptions.ConnectionError:
        print("\nError: Revisa tu conexión a internet.")
    except requests.exceptions.RequestException as e:
        print(f"\nError en la petición: {e}")

if __name__ == "__main__":
    consultar_clima()