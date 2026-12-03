#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
import os
import re
from datetime import datetime
from funciones_aux import lento, linea, cargar_datos, guardar_datos

try:
    from telegram import Update, ReplyKeyboardMarkup, ReplyKeyboardRemove
    from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
    from PIL import Image
    import pytesseract
    pytesseract.pytesseract.tesseract_cmd = '/data/data/com.termux/files/usr/bin/tesseract'
    os.environ['TESSDATA_PREFIX'] = '/data/data/com.termux/files/usr/share/tessdata'
except ImportError:
    lento("  ⚠️ Faltan librerías. Ejecuta:", 0.03)
    lento("     pip install python-telegram-bot==13.7 pillow pytesseract", 0.03)
    exit()

# ─────────── CONFIGURACIÓN ───────────
TOKEN = "9287068233:AAHEygv5VyiINKFCfiXm3yFQbe-UIsDkRAQ"  # ← Tu token del BotFather
MODO_GUARDAR_TEXTO = False   # Estado: esperando texto
datos_temporales = {}         # Datos que se van leyendo

# ─────────── LEER DATOS DE IMAGEN ───────────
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

# ─────────── COMANDOS DEL BOT ───────────
def start(update: Update, context: CallbackContext):
    global MODO_GUARDAR_TEXTO
    MODO_GUARDAR_TEXTO = False
    update.message.reply_text(
        "🤖 ¡Hola! Bienvenido a KAOS\n\n"
        "Comandos disponibles:\n"
        "/1 — 📝 Guardar nueva persona (modo texto)\n"
        "/lista — 📋 Ver todas las personas\n"
        "/buscar — 🔍 Buscar persona\n"
        "/ayuda — ❓ Ver comandos\n\n"
        "📷 También podés enviarme una imagen directamente y yo leo los datos por ti!",
        reply_markup=ReplyKeyboardRemove()
    )

def ayuda(update: Update, context: CallbackContext):
    update.message.reply_text(
        "📖 COMANDOS DISPONIBLES:\n\n"
        "/1 — 📝 Guardar nueva persona paso a paso\n"
        "/lista — 📋 Ver listado completo\n"
        "/buscar — 🔍 Buscar por nombre o celular\n"
        "/cancelar — ❌ Cancelar operación actual\n"
        "/ayuda — ❓ Mostrar esta ayuda\n\n"
        "📷 Enviame una imagen y extraigo los datos automáticamente."
    )

def cmd_uno(update: Update, context: CallbackContext):
    global MODO_GUARDAR_TEXTO, datos_temporales
    MODO_GUARDAR_TEXTO = True
    datos_temporales = {"paso": 0}
    update.message.reply_text("📝 Modo guardar activado.\nEscribe el NOMBRE COMPLETO:")

def cancelar(update: Update, context: CallbackContext):
    global MODO_GUARDAR_TEXTO, datos_temporales
    MODO_GUARDAR_TEXTO = False
    datos_temporales = {}
    update.message.reply_text("❌ Operación cancelada. Escribí /ayuda para ver opciones.")

def lista(update: Update, context: CallbackContext):
    personas = cargar_datos()
    if not personas:
        update.message.reply_text("📋 Todavía no hay personas guardadas.")
        return
    
    texto = "📋 LISTA COMPLETA:\n\n"
    for idx, p in enumerate(personas, 1):
        nombre = p.get("nombre_completo", "Sin nombre")
        cedula = p.get("numero_cedula", "")
        celular = p.get("celular", "")
        texto += f"{idx}. {nombre} | {cedula} | {celular}\n"
        if len(texto) > 3500:
            update.message.reply_text(texto)
            texto = ""
    if texto:
        update.message.reply_text(texto)

def buscar(update: Update, context: CallbackContext):
    update.message.reply_text("🔍 Escribe el nombre o número a buscar:")
    context.user_data["esperando_busqueda"] = True

# ─────────── MENSAJES DE TEXTO ───────────
def recibir_texto(update: Update, context: CallbackContext):
    global MODO_GUARDAR_TEXTO, datos_temporales
    
    # Búsqueda
    if context.user_data.get("esperando_busqueda"):
        termino = update.message.text.strip().lower()
        personas = cargar_datos()
        coincidencias = []
        for p in personas:
            nombre = p.get("nombre_completo", "").lower()
            celular = p.get("celular", "").lower()
            cedula = p.get("numero_cedula", "").lower()
            if termino in nombre or termino in celular or termino in cedula:
                coincidencias.append(p)
        
        context.user_data["esperando_busqueda"] = False
        if not coincidencias:
            update.message.reply_text("❌ No se encontraron coincidencias.")
        else:
            texto = f"🔍 Encontré {len(coincidencias)} resultado(s):\n\n"
            for p in coincidencias:
                texto += f"👤 {p.get('nombre_completo', 'Sin nombre')}\n"
                texto += f"   C.I.: {p.get('numero_cedula', '—')}\n"
                texto += f"   📱 {p.get('celular', '—')}\n\n"
            update.message.reply_text(texto)
        return
    
    # Modo guardar paso a paso
    if MODO_GUARDAR_TEXTO:
        paso = datos_temporales.get("paso", 0)
        
        if paso == 0:
            datos_temporales["nombre_completo"] = update.message.text.strip()
            datos_temporales["paso"] = 1
            update.message.reply_text("✅ Nombre anotado.\nAhora escribe la CÉDULA / N°:")
        
        elif paso == 1:
            datos_temporales["numero_cedula"] = update.message.text.strip()
            datos_temporales["paso"] = 2
            update.message.reply_text("✅ Cédula anotada.\nAhora escribe el CELULAR:")
        
        elif paso == 2:
            datos_temporales["celular"] = update.message.text.strip()
            datos_temporales["paso"] = 3
            update.message.reply_text("✅ Celular anotado.\nInformación adicional (empresa/entidad):")
        
        elif paso == 3:
            datos_temporales["informacion_extra"] = update.message.text.strip()
            
            p = {
                "nombre_completo": datos_temporales.get("nombre_completo", ""),
                "numero_cedula": datos_temporales.get("numero_cedula", ""),
                "celular": datos_temporales.get("celular", ""),
                "informacion_extra": datos_temporales.get("informacion_extra", ""),
                "donde_vive": "",
                "barrio": "",
                "ciudad": "",
                "edad": "",
                "profesion": "",
            }
            
            personas = cargar_datos()
            personas.append(p)
            guardar_datos(personas)
            
            MODO_GUARDAR_TEXTO = False
            datos_temporales = {}
            update.message.reply_text(
                f"✅ GUARDADO EXITOSAMENTE\n\n"
                f"👤 {p['nombre_completo']}\n"
                f"🆔 {p['numero_cedula']}\n"
                f"📱 {p['celular']}\n"
                f"📝 {p['informacion_extra']}\n\n"
                "Escribí /1 para agregar otra o /lista para ver todo."
            )
        return
    
    update.message.reply_text("Hola! Usa /ayuda para ver los comandos o enviame una foto 📷")

# ─────────── RECIBIR IMAGEN ───────────
def recibir_imagen(update: Update, context: CallbackContext):
    update.message.reply_text("📷 Recibí la imagen... Leyendo datos, por favor espera ⏳")
    
    try:
        foto = update.message.photo[-1].get_file()
        ruta_temp = f"temp_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        foto.download(ruta_temp)
        
        imagen = Image.open(ruta_temp)
        texto = pytesseract.image_to_string(imagen, lang='spa')
        datos = extraer_datos_del_texto(texto)
        
        os.remove(ruta_temp)  # Borrar archivo temporal
        
        if not datos.get("nombre_completo") and not datos.get("celular") and not datos.get("numero_cedula"):
            update.message.reply_text("⚠️ No pude leer bien los datos. Intenta con otra imagen o usa /1 para escribirlo manualmente.")
            return
        
        # Mostrar lo que se leyó
        resumen = "📋 DATOS DETECTADOS:\n\n"
        resumen += f"👤 Nombre:   {datos.get('nombre_completo', 'No detectado')}\n"
        resumen += f"🆔 Cédula:   {datos.get('numero_cedula', 'No detectado')}\n"
        resumen += f"📱 Celular:  {datos.get('celular', 'No detectado')}\n"
        resumen += f"🏷️ Origen:   {datos.get('informacion_extra', 'No detectado')}\n\n"
        resumen += "✅ ¿Guardar esta persona?\nResponde: SÍ o NO"
        
        context.user_data["datos_pendientes"] = datos
        update.message.reply_text(resumen)
        
    except Exception as e:
        update.message.reply_text(f"❌ Error al procesar la imagen: {str(e)}")

# ─────────── CONFIRMAR GUARDADO ───────────
def confirmar(update: Update, context: CallbackContext):
    respuesta = update.message.text.strip().upper()
    datos_pendientes = context.user_data.get("datos_pendientes")
    
    if datos_pendientes and respuesta in ["SI", "SÍ", "YES", "OK", "GUARDAR"]:
        personas = cargar_datos()
        personas.append({
            **datos_pendientes,
            "donde_vive": "", "barrio": "", "ciudad": "", "edad": "", "profesion": "",
        })
        guardar_datos(personas)
        context.user_data["datos_pendientes"] = None
        update.message.reply_text("✅ GUARDADO EXITOSAMENTE 🎉\nEnviame otra imagen o usa /lista para ver todo.")
        return
    
    elif datos_pendientes and respuesta in ["NO", "CANCELAR", "NO", "N"]:
        context.user_data["datos_pendientes"] = None
        update.message.reply_text("❌ No se guardó. Enviame otra imagen cuando quieras.")
        return
    
    recibir_texto(update, context)

# ─────────── INICIAR BOT ───────────
def ejecutar_bot_telegram():
    if TOKEN == "PON_TU_TOKEN_AQUI":
        linea()
        lento("  ⚠️ Debes poner tu TOKEN de Telegram primero!", 0.03)
        lento("     Consíguelo en: @BotFather en Telegram", 0.03)
        lento("     Y ponlo en la línea TOKEN = '...' al inicio de bot_telegram.py", 0.03)
        linea()
        return
    
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher
    
    # Comandos
    dp.add_handler(CommandHandler('start', start))
    dp.add_handler(CommandHandler('ayuda', ayuda))
    dp.add_handler(CommandHandler('1', cmd_uno))
    dp.add_handler(CommandHandler('cancelar', cancelar))
    dp.add_handler(CommandHandler('lista', lista))
    dp.add_handler(CommandHandler('buscar', buscar))
    
    # Mensajes
    dp.add_handler(MessageHandler(Filters.photo, recibir_imagen))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, confirmar))
    
    linea()
    lento("       🤖 BOT DE TELEGRAM — KAOS", 0.05)
    linea()
    lento("  ✅ Bot iniciado correctamente!", 0.05)
    lento("  💡 Abre Telegram y busca tu bot por su nombre", 0.03)
    lento("  💡 Escribe /start para empezar", 0.03)
    lento("  ⚠️ Presiona Ctrl + C para detener el bot", 0.03)
    linea()
    
    try:
        updater.start_polling()
        updater.idle()
    except KeyboardInterrupt:
        lento("\n  👋 Bot detenido. Volviendo a KAOS...", 0.03)
        time.sleep(0.8)

if __name__ == "__main__":
    ejecutar_bot_telegram()
