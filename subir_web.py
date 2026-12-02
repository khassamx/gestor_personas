#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import threading
import time
import os
from flask import Flask, render_template_string, request, flash
from datetime import datetime
from funciones_aux import lento, linea, cargar_datos, guardar_datos

try:
    from PIL import Image
    import pytesseract
    pytesseract.pytesseract.tesseract_cmd = '/data/data/com.termux/files/usr/bin/tesseract'
except ImportError:
    lento("  ⚠️ Faltan librerías. Ejecuta: pip install flask pytesseract pillow", 0.03)
    exit()

app = Flask(__name__)
app.secret_key = 'kaos_secreto_2026'

CARPETA_SUBIDAS = "imagenes_web"
os.makedirs(CARPETA_SUBIDAS, exist_ok=True)

HTML_PLANTILLA = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KAOS — Subir Imágenes</title>
    <style>
        *{box-sizing:border-box;margin:0;padding:0;font-family:monospace;}
        body{background:#0a0a0a;color:#0f0;padding:20px;max-width:700px;margin:0 auto;min-height:100vh;}
        h1{text-align:center;border-bottom:2px solid #0f0;padding-bottom:20px;margin-bottom:30px;}
        .caja{border:2px solid #0f0;border-radius:10px;padding:25px;background:#111;margin-bottom:20px;}
        input[type="file"]{background:#222;color:#fff;padding:10px;border-radius:5px;width:100%;margin:10px 0;}
        button{background:#0f0;color:#000;border:none;padding:12px 25px;font-weight:bold;border-radius:5px;cursor:pointer;font-size:16px;width:100%;}
        button:hover{background:#0c0;}
        .datos{margin-top:20px;padding:15px;border:1px solid #0ff;border-radius:5px;background:#011;}
        .campo{margin:8px 0;}
        label{color:#0ff;display:inline-block;width:180px;}
        input[type="text"]{background:#222;border:1px solid #0f0;color:#fff;padding:8px;width:calc(100% - 190px);border-radius:3px;}
        .mensaje{padding:10px;border-radius:5px;margin:15px 0;text-align:center;}
        .exito{background:#030;color:#0f0;border:1px solid #0f0;}
        .info{background:#033;color:#0ff;border:1px solid #0ff;}
        .cerrar{position:fixed;top:15px;right:15px;background:#f00;color:#fff;border:none;padding:10px 20px;border-radius:4px;cursor:pointer;}
        .cerrar:hover{background:#a00;}
        .preview{max-width:100%;margin:15px 0;border:1px solid #0f0;}
        hr{border:none;border-top:1px solid #333;margin:20px 0;}
    </style>
</head>
<body>
    <button class="cerrar" onclick="window.open('', '_self').close()">✕ Cerrar</button>
    <h1>╔══════════════════════════════╗<br>   📷 LEER DATOS DESDE IMAGEN<br>╚══════════════════════════════╝</h1>

    {% with mensajes = get_flashed_messages(with_categories=true) %}
      {% if mensajes %}
        {% for categoria, msg in mensajes %}
          <div class="mensaje {{categoria}}">{{msg}}</div>
        {% endfor %}
      {% endif %}
    {% endwith %}

    <div class="caja">
        <h3>📤 1. Seleccioná tu imagen</h3>
        <form method="post" enctype="multipart/form-data">
            <input type="file" name="imagen" accept="image/*" required>
            <button type="submit">🔍 EXTRAER DATOS</button>
        </form>
    </div>

    {% if datos_extraidos %}
    <div class="caja">
        <h3>📋 2. Datos detectados — Revisá y completá</h3>
        {% if imagen_guardada %}
        <p style="color:#0ff;font-size:12px;">✅ Imagen guardada: {{imagen_guardada}}</p>
        {% endif %}
        <form method="post" action="/guardar">
            <div class="campo">
                <label>Nombre completo:</label>
                <input type="text" name="nombre_completo" value="{{datos_extraidos.nombre_completo}}">
            </div>
            <div class="campo">
                <label>Cédula / Documento:</label>
                <input type="text" name="numero_cedula" value="{{datos_extraidos.numero_cedula}}">
            </div>
            <div class="campo">
                <label>Celular / Teléfono:</label>
                <input type="text" name="celular" value="{{datos_extraidos.celular}}">
            </div>
            <div class="campo">
                <label>Dirección / Dónde vive:</label>
                <input type="text" name="donde_vive" value="{{datos_extraidos.donde_vive}}">
            </div>
            <div class="campo">
                <label>Barrio:</label>
                <input type="text" name="barrio" value="{{datos_extraidos.barrio}}">
            </div>
            <div class="campo">
                <label>Ciudad:</label>
                <input type="text" name="ciudad" value="{{datos_extraidos.ciudad}}">
            </div>
            <div class="campo">
                <label>Edad:</label>
                <input type="text" name="edad" value="{{datos_extraidos.edad}}">
            </div>
            <div class="campo">
                <label>Profesión:</label>
                <input type="text" name="profesion" value="{{datos_extraidos.profesion}}">
            </div>
            <div class="campo">
                <label>Información adicional:</label>
                <input type="text" name="informacion_extra" value="{{datos_extraidos.informacion_extra}}">
            </div>
            <hr>
            <button type="submit">💾 GUARDAR PERSONA</button>
        </form>
    </div>
    {% endif %}

</body>
</html>
"""

datos_temporales = {}
nombre_imagen_guardada = ""

def extraer_datos_del_texto(texto):
    import re
    datos = {}
    
    nombre_match = re.search(r'(?:nombre|titular|señor|señora)[:\s]+([A-ZÁ-Ž][A-ZÁ-Ž\s]{4,})', texto, re.IGNORECASE)
    if nombre_match:
        datos["nombre_completo"] = nombre_match.group(1).strip()
    
    ci_match = re.search(r'(?:cedula|ci|c\.i|documento|id)[:\s]*([\d\.-]{6,12})', texto, re.IGNORECASE)
    if ci_match:
        datos["numero_cedula"] = ci_match.group(1).replace('.', '').replace('-', '')
    
    tel_match = re.search(r'(?:celular|telefono|tel)[:\s]*(\+?[\d\s-]{8,14})', texto, re.IGNORECASE)
    if tel_match:
        datos["celular"] = tel_match.group(1).strip()
    
    dir_match = re.search(r'(?:direccion|domicilio|dirección)[:\s]+(.+)', texto, re.IGNORECASE)
    if dir_match:
        datos["donde_vive"] = dir_match.group(1).strip()
    
    return datos

@app.route('/', methods=['GET', 'POST'])
def index():
    global datos_temporales, nombre_imagen_guardada
    
    if request.method == 'POST':
        if 'imagen' in request.files:
            archivo = request.files['imagen']
            if archivo.filename == '':
                flash('Seleccioná una imagen primero', 'info')
                return render_template_string(HTML_PLANTILLA)
            
            nombre_imagen_guardada = datetime.now().strftime("%Y%m%d_%H%M%S_") + archivo.filename
            ruta_guardado = os.path.join(CARPETA_SUBIDAS, nombre_imagen_guardada)
            archivo.save(ruta_guardado)
            
            try:
                imagen = Image.open(ruta_guardado)
                texto = pytesseract.image_to_string(imagen, lang='spa')
                datos_temporales = extraer_datos_del_texto(texto)
                flash(f'✅ Imagen procesada — {nombre_imagen_guardada}', 'exito')
            except Exception as e:
                flash(f'❌ Error al leer: {str(e)}', 'error')
                datos_temporales = {}
    
    return render_template_string(HTML_PLANTILLA, 
        datos_extraidos=datos_temporales,
        imagen_guardada=nombre_imagen_guardada)

@app.route('/guardar', methods=['POST'])
def guardar():
    global datos_temporales, nombre_imagen_guardada
    
    p = {
        "nombre_completo": request.form.get("nombre_completo", "").strip(),
        "numero_cedula": request.form.get("numero_cedula", "").strip(),
        "celular": request.form.get("celular", "").strip(),
        "donde_vive": request.form.get("donde_vive", "").strip(),
        "barrio": request.form.get("barrio", "").strip(),
        "ciudad": request.form.get("ciudad", "").strip(),
        "edad": request.form.get("edad", "").strip(),
        "profesion": request.form.get("profesion", "").strip(),
        "informacion_extra": request.form.get("informacion_extra", "").strip(),
    }
    
    personas = cargar_datos()
    personas.append(p)
    guardar_datos(personas)
    
    datos_temporales = {}
    nombre_imagen_guardada = ""
    flash('✅ PERSONA GUARDADA EXITOSAMENTE ✓', 'exito')
    return render_template_string(HTML_PLANTILLA, datos_extraidos={})

def abrir_navegador():
    time.sleep(1.5)
    import webbrowser
    webbrowser.open("http://127.0.0.1:5001")

def ejecutar_web_subida():
    linea()
    lento("       📷 CARGAR IMÁGENES DESDE PÁGINA WEB", 0.05)
    linea()
    
    lento("  🚀 Iniciando servidor web...", 0.03)
    hilo = threading.Thread(target=abrir_navegador)
    hilo.daemon = True
    hilo.start()
    
    lento("  ✅ Página disponible en: http://127.0.0.1:5001", 0.05)
    lento("  💡 Se abre automáticamente en tu navegador", 0.03)
    lento("  ⚠️ Cuando termines, cierra la pestaña y presiona Ctrl + C aquí", 0.03)
    linea()
    
    try:
        app.run(host='127.0.0.1', port=5001)
    except KeyboardInterrupt:
        lento("\n  👋 Servidor cerrado. Volviendo a KAOS...", 0.03)
        time.sleep(1)

if __name__ == "__main__":
    ejecutar_web_subida()
