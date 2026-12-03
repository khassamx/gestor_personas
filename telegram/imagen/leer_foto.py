#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes
import os, sys
from datetime import datetime
from PIL import Image
import pytesseract
from .extraer_datos import extraer
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from funciones_aux import cargar_datos, guardar_datos
from usuarios.gestor import verificar_telegram

pytesseract.pytesseract.tesseract_cmd = '/data/data/com.termux/files/usr/bin/tesseract'
os.environ['TESSDATA_PREFIX'] = '/data/data/com.termux/files/usr/share/tessdata'

CARPETA_TEMP = os.path.join(os.path.dirname(__file__), "temp")
os.makedirs(CARPETA_TEMP, exist_ok=True)

async def recibir_imagen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    ok, nombre_usuario = verificar_telegram(uid)
    if not ok:
        await update.message.reply_text("⚠️ Usa /start primero")
        return
    msg = await update.message.reply_text("📷 Leyendo imagen... ⏳")
    try:
        foto = await update.effective_message.photo[-1].get_file()
        arch = os.path.join(CARPETA_TEMP, f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg")
        await foto.download_to_drive(arch)
        img = Image.open(arch)
        texto = pytesseract.image_to_string(img, lang='spa')
        os.remove(arch)
        if not texto.strip():
            await msg.edit_text("⚠️ No pude leer el texto. Intenta con más luz o escribe /nuevo")
            return
        datos = extraer(texto)
        context.user_data["datos_pendientes"] = datos
        context.user_data["quien_cargo"] = nombre_usuario
        res = "📋 DATOS DETECTADOS:\n\n"
        res += f"👤 Nombre:  {datos.get('nombre_completo','—')}\n"
        res += f"🆔 Cédula:  {datos.get('numero_cedula','—')}\n"
        res += f"📱 Celular: {datos.get('celular','—')}\n"
        res += f"🏷️ Origen:  {datos.get('informacion_extra','—')}\n\n"
        res += "✅ ¿Guardar? Responde: SÍ o NO"
        await msg.edit_text(res)
    except Exception as e:
        await msg.edit_text(f"❌ Error: {str(e)}\nUsa /nuevo para escribir manual")
