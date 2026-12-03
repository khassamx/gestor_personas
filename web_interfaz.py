#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from funciones_aux import lento, linea, cargar_datos

try:
    from flask import Flask
except ImportError:
    lento("  ⚠️ Flask no está instalado. Ejecuta: pip install flask")
    lento("     Esta opción no estará disponible hasta que lo instales.")
    linea()
    Flask = None

def ejecutar_web_interfaz():
    if not Flask:
        return
    
    linea()
    lento("  🌐 INTERFAZ WEB — Iniciando...")
    linea()
    lento("  ✅ Abre en tu navegador: http://127.0.0.1:5002")
    lento("  ⚠️ Presiona Ctrl + C para cerrar")
    linea()
    
    app = Flask(__name__)
    
    @app.route('/')
    def index():
        personas = cargar_datos()
        
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>KAOS — Interfaz Web</title>
            <style>
                body { background: #000; color: #0f0; font-family: monospace; padding: 20px; max-width: 900px; margin: 0 auto; }
                h1 { text-align: center; border-bottom: 1px solid #0f0; padding-bottom: 10px; }
                h2 { color: #0ff; }
                table { border-collapse: collapse; width: 100%; margin-top: 20px; }
                th, td { border: 1px solid #0f0; padding: 10px; text-align: left; }
                th { background: #111; color: #ff0; }
                tr:hover { background: #111; }
            </style>
        </head>
        <body>
            <h1>🄺🄰🄾🅂 — GESTOR DE INFORMACIÓN PERSONAL</h1>
            <h2>📊 Total registros: """ + str(len(personas)) + """</h2>
            
            <table>
                <tr>
                    <th>#</th>
                    <th>Nombre Completo</th>
                    <th>Cédula / N°</th>
                    <th>Celular</th>
                    <th>Información Adicional</th>
                </tr>
        """
        
        for idx, p in enumerate(personas, 1):
            nombre = p.get('nombre_completo', '')
            cedula = p.get('numero_cedula', '')
            celular = p.get('celular', '')
            extra = p.get('informacion_extra', '')
            html += f"""
                <tr>
                    <td>{idx}</td>
                    <td>{nombre}</td>
                    <td>{cedula}</td>
                    <td>{celular}</td>
                    <td>{extra}</td>
                </tr>
            """
        
        html += """
            </table>
        </body>
        </html>
        """
        return html
    
    try:
        app.run(host='127.0.0.1', port=5002, debug=False)
    except KeyboardInterrupt:
        lento("\n  👋 Interfaz web cerrada")
        time.sleep(0.5)

if __name__ == "__main__":
    ejecutar_web_interfaz()
