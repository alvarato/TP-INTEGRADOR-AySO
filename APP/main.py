import urllib.request
import json
import time

# URL de la API (usará el nombre del contenedor de la API en la red de Docker)
URL_BASE = "http://api-clima:5000"

def consultar_api(endpoint):
    try:
        url = f"{URL_BASE}/{endpoint}"
        with urllib.request.urlopen(url, timeout=5) as response:
            data = response.read().decode('utf-8')
            return json.loads(data)
    except Exception as e:
        print(f"\n❌ Error al conectar con la API: {e}")
        return None

def mostrar_menu():
    while True:
        print("\n--- 🌤️ CONSULTOR CLIMÁTICO ---")
        print("1. Ver el clima de hoy")
        print("2. Ver el pronóstico de la semana")
        print("3. Salir")
        
        opcion = input("Selecciona una opción (1-3): ")
        
        if opcion == "1":
            print("\nCargando clima de hoy...")
            datos = consultar_api("clima/hoy")
            if datos:
                print("\n📌 CLIMA DE HOY:")
                print(f"Fecha: {datos['fecha']}")
                print(f"Estado: {datos['estado']}")
                print(f"Temp. Actual: {datos['temperatura_actual']}°C")
                print(f"Máxima: {datos['maxima']}°C | Mínima: {datos['minima']}°C")
                
        elif opcion == "2":
            print("\nCargando pronóstico semanal...")
            datos = consultar_api("clima/semana")
            if datos:
                print("\n📅 PRONÓSTICO DE LA SEMANA:")
                print(f"{'Día':<12} | {'Estado':<10} | {'Máx/Mín':<10}")
                print("-" * 38)
                for dia in datos:
                    print(f"{dia['dia']:<12} | {dia['estado']:<10} | {dia['maxima']}°C / {dia['minima']}°C")
                    
        elif opcion == "3":
            print("\n¡Hasta luego! 👋")
            break
        else:
            print("\n⚠️ Opción no válida. Intenta de nuevo.")
            
        time.sleep(1)

if __name__ == "__main__":
    # Espera breve para asegurar que la API ya haya levantado si se corren juntos
    print("Iniciando cliente...")
    time.sleep(2)
    mostrar_menu()