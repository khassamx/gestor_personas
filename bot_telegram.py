#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
import os
import re
from datetime import datetime
from PIL import Image
import pytesseract

pytesseract.pytesseract.tesseract_cmd = '/data/data/com.termux/files/usr/bin/tesseract'
os.environ['TESSDATA_PREFIX'] = '/data/data/com.termux/files/usr/share/tessdata'

from info import BOT_TOKEN, NOMBRE_BOT, VERSION
TOKEN = BOT_TOKEN

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

from funciones_aux import cargar_datos, guardar_datos, linea, lento

CARPETA_TEMP = "temp_bot"
os.makedirs(CARPETA_TEMP, exist_ok=True)

# ─── FUNCIONES AUXILIARES ───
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

# ─── COMANDOS ───
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["modo_guardar"] = False
    context.user_data["datos_paso"] = 0
    await update.message.reply_text(
        f"🤖 Bienvenido a {NOMBRE_BOT} — v{VERSION}\n\n"
        "📷 Envía una imagen y leo los datos automáticamente.\n"
        "Escribe /comandos para ver todas las opciones."
    )

async def comandos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = """
📖 COMANDOS DISPONIBLES

📝 — Guardar datos
/1 — Guardar nueva persona paso a paso
/cancelar — Cancelar operación actual

📋 — Ver y buscar
/lista — Ver todas las personas guardadas
/buscar — Buscar por nombre, cédula o celular
/cantidad — Ver total de registros

ℹ️ — Información
/ayuda — Cómo usar este bot

📷 Envía una imagen directamente y extraigo los datos por ti ✨
    """
    await update.message.reply_text(texto)

async def ayuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = """
❓ ¿Cómo funciona?

📷 Con imágenes:
1. Envía una foto o captura de pantalla
2. Yo leo el texto automáticamente
3. Te muestro los datos detectados
4. Responde: SÍ para guardar o NO para descartar

✍️ Con texto:
- Usa /1 para escribir los datos manualmente paso a paso
    """
    await update.message.reply_text(texto)

async def cmd_uno(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["modo_guardar"] = True
    context.user_data["datos_paso"] = 0
    context.user_data["datos_temp"] = {}
    await update.message.reply_text("📝 Modo guardar activado.\nEscribe el NOMBRE COMPLETO de la persona:")

async def cancelar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text("❌ Operación cancelada. Escribe /comandos para ver opciones.")

async def cantidad(update: Update, context: ContextTypes.DEFAULT_TYPE):
    personas = cargar_datos()
    await update.message.reply_text(f"📊 Tenés {len(personas)} personas guardadas en total.")

async def lista(update: Update, context: ContextTypes.DEFAULT_TYPE):
    personas = cargar_datos()
    if not personas:
        await update.message.reply_text("📋 Todavía no hay personas guardadas.\nEnvía una imagen o usa /1 para empezar.")
        return
    texto = f"📋 LISTA COMPLETA — {len(personas)} personas\n\n"
    for idx, p in enumerate(personas, 1):
        nombre = p.get("nombre_completo", "Sin nombre")
        cedula = p.get("numero_cedula", "—")
        celular = p.get("celular", "—")
        estrella = " ⭐" if p.get("favorito") else ""
        texto += f"{idx}. {nombre}{estrella}\n   C.I.: {cedula} | 📱 {celular}\n\n"
        if len(texto) > 3000:
            await update.message.reply_text(texto)
            texto = ""
    if texto:
        await update.message.reply_text(texto)

async def buscar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["esperando_busqueda"] = True
    await update.message.reply_text("🔍 Escribe el nombre, cédula o número a buscar:")

# ─── PROCESAR IMAGEN ───
async def recibir_imagen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    mensaje = await update.message.reply_text("📷 Recibí la imagen... leyendo datos ⏳")
    try:
        foto = await update.effective_message.photo[-1].get_file()
        nombre_archivo = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        ruta_imagen = os.path.join(CARPETA_TEMP, nombre_archivo)
        await foto.download_to_drive(ruta_imagen)
        
        imagen = Image.open(ruta_imagen)
        texto_leido = pytesseract.image_to_string(imagen, lang='spa')
        os.remove(ruta_imagen)
        
        if not texto_leido.strip():
            await mensaje.edit_text("⚠️ No pude leer el texto de la imagen.\nIntenta con otra más clara o usa /1.")
            return
        
        datos = extraer_datos_del_texto(texto_leido)
        context.user_data["datos_pendientes"] = datos
        
        resumen = "📋 DATOS DETECTADOS:\n\n"
        resumen += f"👤 Nombre:   {datos.get('nombre_completo') or 'No detectado'}\n"
        resumen += f"🆔 Cédula:   {datos.get('numero_cedula') or 'No detectado'}\n"
        resumen += f"📱 Celular:  {datos.get('celular') or 'No detectado'}\n"
        resumen += f"🏷️ Origen:   {datos.get('informacion_extra') or 'No detectado'}\n\n"
        resumen += "¿Guardar esta persona? Responde: SÍ o NO"
        await mensaje.edit_text(resumen)
    except Exception as e:
        await mensaje.edit_text(f"❌ Error al procesar la imagen: {str(e)}")

# ─── PROCESAR TEXTO ───
async def recibir_texto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text.strip()
    
    datos_pend = context.user_data.get("datos_pendientes")
    if datos_pend:
        if texto.upper() in ["SÍ", "SI", "OK", "GUARDAR"]:
            personas = cargar_datos()
            personas.append({**datos_pend, "favorito": False})
            guardar_datos(personas)
            context.user_data["datos_pendientes"] = None
            await update.message.reply_text(
                f"✅ GUARDADO EXITOSAMENTE 🎉\n\n"
                f"👤 {datos_pend.get('nombre_completo', 'Sin nombre')}\n"
                f"📱 {datos_pend.get('celular', '—')}\n\n"
                "Envíame otra imagen o usa /lista para ver todo."
            )
        elif texto.upper() in ["NO", "CANCELAR", "N"]:
            context.user_data["datos_pendientes"] = None
            await update.message.reply_text("❌ No se guardó. Envíame otra imagen cuando quieras.")
        else:
            await update.message.reply_text("Responde con: SÍ o NO")
        return
    
    if context.user_data.get("esperando_busqueda"):
        termino = texto.lower()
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
            await update.message.reply_text("❌ No se encontraron coincidencias.")
        else:
            resp = f"🔍 Encontré {len(coincidencias)} resultado(s):\n\n"
            for p in coincidencias:
                resp += f"👤 {p.get('nombre_completo', 'Sin nombre')}\n"
                resp += f"   C.I.: {p.get('numero_cedula', '—')} | 📱 {p.get('celular', '—')}\n\n"
            await update.message.reply_text(resp)
        return
    
    if context.user_data.get("modo_guardar"):
        paso = context.user_data.get("datos_paso", 0)
        temp = context.user_data.get("datos_temp", {})
        
        if paso == 0:
            temp["nombre_completo"] = texto
            context.user_data["datos_paso"] = 1
            await update.message.reply_text("✅ Nombre anotado. Ahora escribe la CÉDULA / N°:")
        elif paso == 1:
            temp["numero_cedula"] = texto
            context.user_data["datos_paso"] = 2
            await update.message.reply_text("✅ Cédula anotada. Ahora escribe el CELULAR:")
        elif paso == 2:
            temp["celular"] = texto
            context.user_data["datos_paso"] = 3
            await update.message.reply_text("✅ Celular anotado. Información adicional (empresa/entidad):")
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
            await update.message.reply_text(
                f"✅ GUARDADO EXITOSAMENTE 🎉\n\n"
                f"👤 {p['nombre_completo']}\n📱 {p['celular']}\n\n"
                "Escribe /1 para agregar otra o /lista para ver todo."
            )
        context.user_data["datos_temp"] = temp
        return
    
    await update.message.reply_text("Hola! 👋 Envíame una imagen para leer los datos o escribe /comandos.")

# ─── INICIAR BOT ───
def ejecutar_bot_telegram():
    if not TOKEN:
        linea()
        lento("  ⚠️ Token no configurado en info.py", 0.03)
        return
    
    linea()
    lento(f"       🤖 {NOMBRE_BOT} — v{VERSION}", 0.05)
    linea()
    lento("  ⏳ Iniciando...", 0.03)
    
    application = ApplicationBuilder().token(TOKEN).build()
    
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('comandos', comandos))
    application.add_handler(CommandHandler('ayuda', ayuda))
    application.add_handler(CommandHandler('1', cmd_uno))
    application.add_handler(CommandHandler('cancelar', cancelar))
    application.add_handler(CommandHandler('cantidad', cantidad))
    application.add_handler(CommandHandler('lista', lista))
    application.add_handler(CommandHandler('buscar', buscar))
    
    application.add_handler(MessageHandler(filters.PHOTO, recibir_imagen))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_texto))
    
    lento("  ✅ Bot iniciado correctamente!", 0.05)
    lento("  💡 Abre Telegram, busca tu bot y escribe /start", 0.03)
    lento("  ⚠️ Presiona Ctrl + C para detenerlo", 0.03)
    linea()
    
    try:
        application.run_polling()
    except KeyboardInterrupt:
        lento("\n  👋 Bot detenido. Volviendo a KAOS...", 0.03)
        time.sleep(0.5)

if __name__ == "__main__":
    ejecutar_bot_telegram()
