#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo Web
Se conecta con el main.py principal
"""
import sys
import os

# Conectar con carpeta principal
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, render_template_string
from funciones_aux import cargar_datos

app = Flask(__name__)
HOST = "127.0.0.1"
PUERTO = 5000

@app.route('/')
def inicio():
    personas = cargar_datos()
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>KAOS — Web</title>
        <style>
            body {{ font-family: sans-serif; max-width: 900px; margin: 0 auto; padding: 20px; }}
            h1 {{ text-align: center; color: #2c3e50; }}
            .card {{ background: #f8f9fa; padding: 15px; margin: 10px 0; border-radius: 8px; }}
        </style>
    </head>
    <body>
        <h1>🄺🄰🄾🅂 — Registros</h1>
        <p>Total: {len(personas)} personas</p>
        {"".join([f'<div class="card"><strong>{p.get("nombre_completo", "—")}</strong><br>C.I.: {p.get("numero_cedula", "—")} | Cel: {p.get("celular", "—")}</div>' for p in personas])}
    </body>
    </html>
    """

def iniciar_servidor():
    print(f"  🌐 Servidor Web: http://{HOST}:{PUERTO}")
    print("  ⚠️ Presiona Ctrl + C para detener")
    app.run(host=HOST, port=PUERTO, debug=False)

if __name__ == "__main__":
    iniciar_servidor()
