from flask import Flask, jsonify
from datetime import datetime, timedelta

app = Flask(__name__)

# Datos dummy fijos
DATOS_HOY = {
    "fecha": "2026-06-22",
    "temperatura_actual": 22,
    "maxima": 26,
    "minima": 15,
    "estado": "Soleado"
}

DATOS_SEMANA = [
    {"dia": "Lunes", "maxima": 26, "minima": 15, "estado": "Soleado"},
    {"dia": "Martes", "maxima": 24, "minima": 14, "estado": "Nublado"},
    {"dia": "Miércoles", "maxima": 21, "minima": 12, "estado": "Lluvia"},
    {"dia": "Jueves", "maxima": 23, "minima": 13, "estado": "Nublado"},
    {"dia": "Viernes", "maxima": 25, "minima": 15, "estado": "Soleado"},
    {"dia": "Sábado", "maxima": 27, "minima": 16, "estado": "Soleado"},
    {"dia": "Domingo", "maxima": 22, "minima": 14, "estado": "Lluvia"}
]

# Endpoint 1: Clima de hoy
@app.route('/clima/hoy', methods=['GET'])
def obtener_clima_hoy():
    return jsonify(DATOS_HOY)

# Endpoint 2: Clima de la semana (hoy + 6 días)
@app.route('/clima/semana', methods=['GET'])
def obtener_clima_semana():
    return jsonify(DATOS_SEMANA)

if __name__ == '__main__':
    # Se ejecuta en el puerto 5000 y escucha en todas las interfaces
    app.run(host='0.0.0.0', port=5000)