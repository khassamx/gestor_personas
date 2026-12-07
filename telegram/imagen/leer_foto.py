#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Lectura de Imágenes
Recibe fotos, extrae texto con OCR y muestra los datos encontrados
"""
import os
import uuid
from telegram import Update
from telegram.ext import ContextTypes
from PIL import Image
import pytesseract
from extraer_datos import extraer

# Configurar ruta de Tesseract (ajusta según tu sistema)
pytesseract.pytesseract.tesseract_cmd = '/data/data/com.termux/files/usr/bin/tesseract'

# Carpeta temporal para guardar imágenes
CARPETA_TEMP = os.path.join(os.path.dirname(__file__), "temp")
os.makedirs(CARPETA_TEMP, exist_ok=True)


async def recibir_imagen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Recibe la imagen, procesa con OCR y devuelve los datos extraídos"""
    # Mensaje de espera
    await update.message.reply_text("📸 Imagen recibida. Procesando...")
    
    # Obtener la foto con mayor resolución
    foto = update.message.photo[-1]
    archivo = await context.bot.get_file(foto.file_id)
    
    # Crear nombre único para el archivo
    nombre_archivo = os.path.join(CARPETA_TEMP, f"{uuid.uuid4().hex}.jpg")
    
    # Descargar la imagen
    await archivo.download_to_drive(nombre_archivo)
    
    try:
        # Leer texto con OCR en español
        imagen = Image.open(nombre_archivo)
        texto = pytesseract.image_to_string(imagen, lang='spa')
        
        if not texto.strip():
            respuesta = """
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│      ⚠️ NO SE DETECTÓ TEXTO               │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

  No pude leer el texto de la imagen.
  Asegúrate de que:
  ✅ La foto esté bien enfocada
  ✅ El texto esté claro
  ✅ La imagen no esté muy oscura

╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│  Intenta con otra foto 📸                 │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
"""
            await update.message.reply_text(respuesta)
            return
        
        # Extraer datos estructurados
        datos = extraer(texto)
        
        # Construir respuesta con diseño
        respuesta = """
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│      ✅ DATOS EXTRAÍDOS                    │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
"""
        if datos["nombre_completo"]:
            respuesta += f"\n  👤 Nombre:\n     {datos['nombre_completo']}"
        
        if datos["numero_cedula"]:
            respuesta += f"\n\n  🪪 Cédula/ID:\n     {datos['numero_cedula']}"
        
        if datos["celular"]:
            respuesta += f"\n\n  📱 Celular:\n     {datos['celular']}"
        
        if datos["direccion"]:
            respuesta += f"\n\n  🏡 Dirección:\n     {datos['direccion']}"
        
        if datos["informacion_extra"]:
            respuesta += f"\n\n  📝 Texto completo:\n     ─────────────────────\n     {datos['informacion_extra'][:300]}"
            if len(datos['informacion_extra']) > 300:
                respuesta += "... (más texto recortado)"
        
        respuesta += """

╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│  ✅ ¿Guardar estos datos? Responde:        │
│     /guardar — Para confirmar              │
│     /cancelar — Para ignorar               │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
"""
        # Guardar datos temporales por si quiere guardarlos
        context.user_data["ultima_extraccion"] = datos
        
        await update.message.reply_text(respuesta)
    
    except Exception as e:
        error = f"""
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│      ❌ ERROR AL PROCESAR                 │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

  {str(e)}

  Verifica que Tesseract esté instalado:
  pkg install tesseract tesseract-data-spa

╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│  Intenta nuevamente 📸                     │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
"""
        await update.message.reply_text(error)
    
    finally:
        # Eliminar imagen temporal
        if os.path.exists(nombre_archivo):
            os.remove(nombre_archivo)
