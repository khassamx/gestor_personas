#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import threading
import time
import webbrowser
from flask import Flask, render_template_string
from funciones_aux import lento, linea, cargar_datos

app = Flask(__name__)

HTML_PLANTILLA = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Gestor KAOS — Base de Datos</title>
    <style>
        *{box-sizing:border-box;margin:0;padding:0;font-family:monospace;}
        body{background:#0a0a0a;color:#0f0;padding:20px;max-width:900px;margin:0 auto;}
        h1{text-align:center;border-bottom:2px solid #0f0;padding-bottom:20px;margin-bottom:30px;}
        .persona{border:1px solid #0f0;border-radius:8px;padding:15px;margin-bottom:15px;background:#111;}
        .campo{margin:5px 0;}
        .etiqueta{color:#0ff;}
        .cerrar{position:fixed;top:15px;right:15px;background:#f00;color:#fff;border:none;padding:10px 20px;border-radius:4px;cursor:pointer;font-weight:bold;}
        .cerrar:hover{background:#a00;}
        .vacio{color:#555;font-style:italic;}
    </style>
</head>
<body>
    <button class="cerrar" onclick="window.close()">✕ Cerrar</button>
    <h1>╔══════════════════════════════╗<br>   GESTOR DE PERSONAS — KAOS<br>╚══════════════════════════════╝</h1>
    <p style="text-align:center;margin-bottom:20px;">Total registros: {{ personas|length }} | Generado: {{ fecha }}</p>
    {% for p in personas %}
    <div class="persona">
        <strong>{{ loop.index }}.</strong> 
        <span class="etiqueta">👤</span> {{ p.nombre_completo or '<span class="vacio">Sin nombre</span>'|safe }}
        {% if p.numero_cedula %}<br><span class="etiqueta">🆔</span> C.I.: {{ p.numero_cedula }}{% endif %}
        {% if p.celular %}<br><span class="etiqueta">📱</span> Celular: {{ p.celular }}{% endif %}
        {% if p.donde_vive %}<br><span class="etiqueta">🏡</span> Vive: {{ p.donde_vive }}{% endif %}
        {% if p.barrio %}<br><span class="etiqueta">🏘️</span> Barrio: {{ p.barrio }}{% endif %}
        {% if p.ciudad %}<br><span class="etiqueta">🌆</span> Ciudad: {{ p.ciudad }}{% endif %}
        {% if p.edad %}<br><span class="etiqueta">🎂</span> Edad: {{ p.edad }}{% endif %}
        {% if p.profesion %}<br><span class="etiqueta">💼</span> Profesión: {{ p.profesion }}{% endif %}
        {% if p.informacion_extra %}<br><span class="etiqueta">📝</span> Notas: {{ p.informacion_extra }}{% endif %}
    </div>
    {% endfor %}
</body>
</html>
"""

@app.route('/')
def pagina_principal():
    from datetime import datetime
    personas = cargar_datos()
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    return render_template_string(HTML_PLANTILLA, personas=personas, fecha=fecha)

def abrir_navegador():
    time.sleep(1.5)
    webbrowser.open("http://127.0.0.1:5000")

def ejecutar_web():
    linea()
    lento("       🌐 INTERFAZ WEB — KAOS", 0.05)
    linea()
    
    lento("  🚀 Iniciando servidor web...", 0.03)
    hilo = threading.Thread(target=abrir_navegador)
    hilo.daemon = True
    hilo.start()
    
    lento("  ✅ Servidor activo en: http://127.0.0.1:5000", 0.05)
    lento("  💡 Se abrirá automáticamente en tu navegador", 0.03)
    lento("  ⚠️ Para cerrar el servidor, presiona Ctrl + C aquí", 0.03)
    linea()
    
    try:
        app.run(host='127.0.0.1', port=5000)
    except KeyboardInterrupt:
        lento("\n  👋 Servidor cerrado. Volviendo al menú KAOS...", 0.03)
        time.sleep(1)

if __name__ == "__main__":
    ejecutar_web()
