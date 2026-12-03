#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
from datetime import datetime
from telegram import Update, ParseMode
from telegram.ext import CallbackContext
from PIL import Image
import pytesseract
from funciones_aux import cargar_datos, guardar_datos

pytesseract.pytesseract.tesseract_cmd = '/data/data/com.termux/files/usr/bin/tesseract'
os.environ['TESSDATA_PREFIX'] = '/data/data/com.termux/files/usr/share/tessdata'

CARPETA_TEMP = "temp_bot"
os.makedirs(CARPETA_TEMP, exist_ok=True)

def limpiar_texto(texto):
    return re.sub(r'\s+', ' ', texto).strip()

def extraer_datos_del_texto(texto):
    datos = {
        "nombre_completo": "",
        "numero_cedula": "",
        "celular": "",
        "informacion_extra": "",
        "donde_vive": "",
        "barrio": "",
        "ciudad": "",
        "edad": "",
        "profesion": "",
    }
    texto = limpiar_texto(texto)
    lineas = [l.strip() for l in texto.split('\n') if l.strip()]
    
    entidades = ["FINANCIERA", "BANCO", "COOPERATIVA", "CAJA", "EMPRESA"]
    for linea in lineas:
        for ent in entidades:
            if ent in linea.upper():
                datos["informacion_extra"] = linea
                break
        if datos["informacion_extra"]:
            break
    
    patron_nombre = re.compile(r'^([A-ZÁ-Ž][a-zá-ž]+\s+[A-ZÁ-Ž][a-zá-ž\s]{4,})$')
    for linea in lineas:
        if len(linea) > 8 and not any(c.isdigit() for c in linea):
            if patron_nombre.match(linea) or linea.istitle():
                datos["nombre_completo"] = linea
                break
    
    ci_match = re.search(r'(?:Cta\.|Cta|C\.I|N°|Cédula|CI)[:\s]*([\d\.-]{6,12})', texto, re.IGNORECASE)
    if ci_match:
        datos["numero_cedula"] = re.sub(r'[.\-]', '', ci_match.group(1))
    else:
        solo_nums = re.findall(r'\b\d{6,12}\b', texto)
        if solo_nums:
            datos["numero_cedula"] = solo_nums[0]
    
    cel_match = re.findall(r'\b09\d[\d\s-]{7,9}\b', texto)
    if cel_match:
        datos["celular"] = re.sub(r'[\s-]', '', cel_match[0])
    
    return datos

def recibir_imagen(update: Update, context: CallbackContext):
    msg = update.message.reply_text("📷 Leyendo imagen... ⏳")
    try:
        foto = update.message.photo[-1].get_file()
        arch = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        ruta = os.path.join(CARPETA_TEMP, arch)
        foto.download(ruta)
        
        img = Image.open(ruta)
        texto = pytesseract.image_to_string(img, lang='spa')
        os.remove(ruta)
        
        if not texto.strip():
            msg.edit_text("⚠️ No pude leer el texto. Intenta con otra imagen más clara o usa /1")
            return
        
        datos = extraer_datos_del_texto(texto)
        context.user_data["datos_pendientes"] = datos
        
        res = "📋 *DATOS DETECTADOS:*\n\n"
        res += f"👤 Nombre:  {datos.get('nombre_completo') or '—'}\n"
        res += f"🆔 Cédula:  {datos.get('numero_cedula') or '—'}\n"
        res += f"📱 Celular: {datos.get('celular') or '—'}\n"
        res += f"🏷️ Origen:  {datos.get('informacion_extra') or '—'}\n\n"
        res += "✅ *¿Guardar?* Responde: SÍ o NO"
        msg.edit_text(res, parse_mode=ParseMode.MARKDOWN)
        
    except Exception as e:
        msg.edit_text(f"❌ Error: {str(e)}\nUsa /1 para escribir manualmente")

def procesar_respuesta_texto(update: Update, context: CallbackContext):
    texto = update.message.text.strip()
    
    datos_pend = context.user_data.get("datos_pendientes")
    if datos_pend:
        if texto.upper() in ["SÍ", "SI", "OK", "GUARDAR"]:
            personas = cargar_datos()
            personas.append({**datos_pend, "favorito": False})
            guardar_datos(personas)
            context.user_data["datos_pendientes"] = None
            update.message.reply_text("✅ *GUARDADO!* 🎉 Envía otra imagen o usa /lista", parse_mode=ParseMode.MARKDOWN)
        elif texto.upper() in ["NO", "CANCELAR", "N"]:
            context.user_data["datos_pendientes"] = None
            update.message.reply_text("❌ No se guardó. Envía otra imagen cuando quieras.")
        else:
            update.message.reply_text("Responde con:\n✅ SÍ para guardar\n❌ NO para cancelar")
        return
    
    if context.user_data.get("esperando_busqueda"):
        termino = texto.lower()
        personas = cargar_datos()
        resul = []
        for p in personas:
            nom = p.get("nombre_completo", "").lower()
            cel = p.get("celular", "").lower()
            ced = p.get("numero_cedula", "").lower()
            if termino in nom or termino in cel or termino in ced:
                resul.append(p)
        context.user_data["esperando_busqueda"] = False
        if not resul:
            update.message.reply_text("❌ Sin resultados. Intenta otro nombre o número.")
        else:
            resp = f"🔍 Encontré *{len(resul)}* resultado(s):\n\n"
            for p in resul:
                resp += f"👤 {p.get('nombre_completo', '—')}\n   🆔 {p.get('numero_cedula', '—')} | 📱 {p.get('celular', '—')}\n\n"
            update.message.reply_text(resp, parse_mode=ParseMode.MARKDOWN)
        return
    
    if context.user_data.get("modo_guardar"):
        paso = context.user_data.get("datos_paso", 0)
        temp = context.user_data.get("datos_temp", {})
        
        if paso == 0:
            temp["nombre_completo"] = texto
            context.user_data["datos_paso"] = 1
            update.message.reply_text("✅ Nombre → CÉDULA / N°:")
        elif paso == 1:
            temp["numero_cedula"] = texto
            context.user_data["datos_paso"] = 2
            update.message.reply_text("✅ Cédula → CELULAR:")
        elif paso == 2:
            temp["celular"] = texto
            context.user_data["datos_paso"] = 3
            update.message.reply_text("✅ Celular → Información adicional (empresa/entidad):")
        elif paso == 3:
            temp["informacion_extra"] = texto
            p = {
                **temp,
                "donde_vive": "", "barrio": "", "ciudad": "", "edad": "", "profesion": "", "favorito": False
            }
            personas = cargar_datos()
            personas.append(p)
            guardar_datos(personas)
            context.user_data.clear()
            update.message.reply_text(
                f"✅ *GUARDADO!*\n\n👤 {p['nombre_completo']}\n📱 {p['celular']}\n\nEscribe /1 para otro o /lista para ver todo.",
                parse_mode=ParseMode.MARKDOWN
            )
        context.user_data["datos_temp"] = temp
        return
    
    update.message.reply_text("Hola! 👋 Envía una foto o escribe /comandos")
