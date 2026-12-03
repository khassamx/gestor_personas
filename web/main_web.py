#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Servidor Web de KAOS
Se conecta con el main.py principal
"""
import sys
import os

# Conectar con la carpeta principal
RUTA_PRINCIPAL = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, RUTA_PRINCIPAL)

from flask import Flask, render_template, request, jsonify, redirect, url_for
from funciones_aux import cargar_datos, guardar_datos
from config_web import HOST, PUERTO, MODO_DEBUG, NOMBRE_SISTEMA, VERSION_WEB

app = Flask(__name__)
app.config['SECRET_KEY'] = 'kaos-secreto-2026'

CARPETA_PLANTILLAS = os.path.join(os.path.dirname(__file__), "plantillas")

# ─── PÁGINAS ───
@app.route('/')
def inicio():
    personas = cargar_datos()
    return f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{NOMBRE_SISTEMA}</title>
    <style>
        body {{ font-family: sans-serif; max-width: 1000px; margin: 0 auto; padding: 20px; background: #f5f5f5; }}
        h1 {{ color: #2c3e50; text-align: center; }}
        .card {{ background: white; padding: 15px; margin: 10px 0; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        .nombre {{ font-weight: bold; font-size: 18px; color: #2980b9; }}
        .info {{ color: #555; margin-top: 5px; }}
        .contador {{ text-align: center; color: #7f8c8d; margin-bottom: 20px; }}
    </style>
</head>
<body>
    <h1>🄺🄰🄾🅂 — Gestor de Personas</h1>
    <p class="contador">Total registros: <strong>{len(personas)}</strong> | Versión {VERSION_WEB}</p>
    
    <h2>📋 Lista de Personas</h2>
    
    {"<div class='card'><em>No hay registros todavía</em></div>" if not personas else ""}
    
    {"".join([f'''
    <div class="card">
        <div class="nombre">{p.get('nombre_completo', 'Sin nombre')}</div>
        <div class="info">
            🆔 Cédula: {p.get('numero_cedula', '—')}<br>
            📱 Celular: {p.get('celular', '—')}<br>
            🏷️ Origen: {p.get('informacion_extra', '—')}<br>
            📅 Carga: {p.get('fecha_carga', '—')}
        </div>
    </div>
    ''' for p in personas])}
    
</body>
</html>
"""

@app.route('/api/lista')
def api_lista():
    """Devuelve los datos en formato JSON"""
    return jsonify(cargar_datos())

def iniciar_servidor():
    """Función que llama al main.py de afuera para arrancar la web"""
    print(f"  🌐 Iniciando servidor web en http://{HOST}:{PUERTO}")
    app.run(host=HOST, port=PUERTO, debug=MODO_DEBUG)

if __name__ == "__main__":
    iniciar_servidor()
