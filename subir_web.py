#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import threading
import time
import os
import re
from datetime import datetime
from flask import Flask, render_template_string, request, flash
from funciones_aux import lento, linea, cargar_datos, guardar_datos

try:
    from PIL import Image
    import pytesseract
    pytesseract.pytesseract.tesseract_cmd = '/data/data/com.termux/files/usr/bin/tesseract'
    os.environ['TESSDATA_PREFIX'] = '/data/data/com.termux/files/usr/share/tessdata'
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
        h1{text-align:center;border-bottom:2px solid #0f0;padding-bottom:20px;margin-bottom:20px;}
        .caja{border:2px solid #0f0;border-radius:10px;padding:20px;background:#111;margin-bottom:20px;}
        input[type="file"]{background:#222;color:#fff;padding:10px;border-radius:5px;width:100%;margin:10px 0;}
        button{border:none;padding:12px 20px;font-weight:bold;border-radius:5px;cursor:pointer;font-size:16px;}
        .btn-verde{background:#0f0;color:#000;width:48%;margin-right:4%;}
        .btn-verde:hover{background:#0c0;}
        .btn-rojo{background:#f00;color:#fff;width:48%;}
        .btn-rojo:hover{background:#a00;}
        .botones{display:flex;gap:4%;margin-top:20px;}
        .campo{margin:10px 0;}
        label{color:#0ff;display:inline-block;width:160px;}
        input[type="text"]{background:#222;border:1px solid #0f0;color:#fff;padding:8px;width:calc(100% - 170px);border-radius:3px;}
        .mensaje{padding:12px;border-radius:5px;margin:15px 0;text-align:center;}
        .exito{background:#030;color:#0f0;border:1px solid #0f0;}
        .info{background:#033;color:#0ff;border:1px solid #0ff;}
        .cerrar{position:fixed;top:15px;right:15px;background:#f00;color:#fff;border:none;padding:10px 20px;border-radius:4px;cursor:pointer;}
        .cerrar:hover{background:#a00;}
        hr{border:none;border-top:1px solid #333;margin:20px 0;}
        .vista-previa{max-width:100%;border:2px solid #0ff;border-radius:8px;margin:10px 0;}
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

    {% if not datos_extraidos %}
    <div class="caja">
        <h3>📤 PASO 1 — Seleccioná tu imagen</h3>
        <form method="post" enctype="multipart/form-data">
            <input type="file" name="imagen" accept="image/*" required>
            <button type="submit" class="btn-verde" style="width:100%;margin-top:10px;">🔍 EXTRAER DATOS</button>
        </form>
    </div>
    {% endif %}

    {% if datos_extraidos %}
    <div class="caja">
        <h3>📋 PASO 2 — Revisá los datos</h3>
        {% if imagen_base64 %}
        <p style="color:#0ff;">🖼️ Imagen cargada:</p>
        <img src="data:image/jpeg;base64,{{imagen_base64}}" class="vista-previa" alt="Vista previa">
        {% endif %}
        
        <form method="post" action="/guardar">
            <div class="campo">
                <label>Nombre completo:</label>
                <input type="text" name="nombre_completo" value="{{datos_extraidos.nombre_completo}}">
            </div>
            <div class="campo">
                <label>Cédula / N°:</label>
                <input type="text" name="numero_cedula" value="{{datos_extraidos.numero_cedula}}">
            </div>
            <div class="campo">
                <label>Celular / Teléfono:</label>
                <input type="text" name="celular" value="{{datos_extraidos.celular}}">
            </div>
            <div class="campo">
                <label>Entidad / Referencia:</label>
                <input type="text" name="informacion_extra" value="{{datos_extraidos.informacion_extra}}">
            </div>
            <div class="campo">
                <label>Dirección:</label>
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
            
            <hr>
            <h3 style="text-align:center;margin-bottom:10px;">⚠️ ¿Guardar esta persona?</h3>
            <div class="botones">
                <button type="button" class="btn-rojo" onclick="window.location.href='/'">❌ CANCELAR</button>
                <button type="submit" class="btn-verde">✅ GUARDAR</button>
            </div>
        </form>
    </div>
    {% endif %}

</body>
</html>
"""

datos_temporales = {}
imagen_base64 = ""

def extraer_datos_del_texto(texto):
    datos = {}
    lineas = [l.strip() for l in texto.split('\n') if l.strip()]
    
    for linea in lineas:
        if "FINANCIERA" in linea.upper() or "BANCO" in linea.upper():
            datos["informacion_extra"] = linea
            break
    
    patron_nombre = re.compile(r'^([A-ZÁ-Ž][a-zá-ž]+\s+[A-ZÁ-Ž][a-zá-ž\s]+)$')
    for linea in lineas:
        m = patron_nombre.match(linea)
        if m and len(linea) > 8:
            datos["nombre_completo"] = linea
            break
    
    if not datos.get("nombre_completo") and len(lineas) >= 2:
        idx_financiera = None
        for i, l in enumerate(lineas):
            if "FINANCIERA" in l.upper():
                idx_financiera = i
                break
        if idx_financiera is not None and idx_financiera + 1 < len(lineas):
            datos["nombre_completo"] = lineas[idx_financiera + 1]
    
    ci_match = re.search(r'(?:Cta\.|Cta|C\.I|N°)\s*[:#]?\s*([\d\.-]{6,12})', texto, re.IGNORECASE)
    if ci_match:
        datos["numero_cedula"] = ci_match.group(1).replace('.', '').replace('-', '')
    else:
        solo_nums = re.findall(r'\b\d{6,12}\b', texto)
        if solo_nums:
            datos["numero_cedula"] = solo_nums[0]
    
    alias_match = re.search(r'(?:Alias|Cel|Tel|Celular)[:\s]*(\d[\d\s-]{7,14})', texto, re.IGNORECASE)
    if alias_match:
        datos["celular"] = alias_match.group(1).strip()
    else:
        nums = re.findall(r'\b09\d{7,8}\b', texto)
        if nums:
            datos["celular"] = nums[0]
    
    return datos

@app.route('/', methods=['GET', 'POST'])
def index():
    global datos_temporales, imagen_base64
    
    if request.method == 'POST':
        if 'imagen' in request.files:
            archivo = request.files['imagen']
            if archivo.filename == '':
                flash('Seleccioná una imagen primero', 'info')
                return render_template_string(HTML_PLANTILLA)
            
            nombre_imagen = datetime.now().strftime("%Y%m%d_%H%M%S_") + archivo.filename
            ruta_guardado = os.path.join(CARPETA_SUBIDAS, nombre_imagen)
            archivo.save(ruta_guardado)
            
            try:
                from base64 import b64encode
                with open(ruta_guardado, "rb") as f:
                    imagen_base64 = b64encode(f.read()).decode()
                
                imagen = Image.open(ruta_guardado)
                texto = pytesseract.image_to_string(imagen, lang='spa')
                datos_temporales = extraer_datos_del_texto(texto)
                flash(f'✅ Imagen procesada — revisá los datos abajo', 'exito')
            except Exception as e:
                flash(f'⚠️ No se pudo leer el texto: {str(e)}', 'info')
                datos_temporales = {}
                imagen_base64 = ""
        return render_template_string(HTML_PLANTILLA, 
            datos_extraidos=datos_temporales,
            imagen_base64=imagen_base64)
    
    # GET: reiniciar todo
    datos_temporales = {}
    imagen_base64 = ""
    return render_template_string(HTML_PLANTILLA, datos_extraidos={})

@app.route('/guardar', methods=['POST'])
def guardar():
    global datos_temporales, imagen_base64
    
    p = {
        "nombre_completo": request.form.get("nombre_completo", "").strip(),
        "numero_cedula": request.form.get("numero_cedula", "").strip(),
        "celular": request.form.get("celular", "").strip(),
        "informacion_extra": request.form.get("informacion_extra", "").strip(),
        "donde_vive": request.form.get("donde_vive", "").strip(),
        "barrio": request.form.get("barrio", "").strip(),
        "ciudad": request.form.get("ciudad", "").strip(),
        "edad": request.form.get("edad", "").strip(),
        "profesion": request.form.get("profesion", "").strip(),
    }
    
    personas = cargar_datos()
    personas.append(p)
    guardar_datos(personas)
    
    mensaje = f"✅ GUARDADO: {p['nombre_completo'] or 'Sin nombre'}"
    datos_temporales = {}
    imagen_base64 = ""
    
    flash(mensaje, 'exito')
    return render_template_string(HTML_PLANTILLA, datos_extraidos={})

def abrir_navegador():
    time.sleep(1.2)
    import webbrowser
    webbrowser.open("http://127.0.0.1:5001")

def ejecutar_web_subida():
    linea()
    lento("       📷 CARGAR IMÁGENES DESDE PÁGINA WEB", 0.05)
    linea()
    
    lento("  🚀 Iniciando servidor...", 0.03)
    hilo = threading.Thread(target=abrir_navegador)
    hilo.daemon = True
    hilo.start()
    
    lento("  ✅ Página: http://127.0.0.1:5001", 0.05)
    lento("  ⚠️ Presiona Ctrl + C para cerrar", 0.03)
    linea()
    
    try:
        app.run(host='127.0.0.1', port=5001)
    except KeyboardInterrupt:
        lento("\n  👋 Servidor cerrado", 0.03)
        time.sleep(0.8)

if __name__ == "__main__":
    ejecutar_web_subida()
