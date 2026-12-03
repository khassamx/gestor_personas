#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import time
from datetime import datetime
from PIL import Image
import pytesseract

# Configuración de Tesseract
pytesseract.pytesseract.tesseract_cmd = '/data/data/com.termux/files/usr/bin/tesseract'
os.environ['TESSDATA_PREFIX'] = '/data/data/com.termux/files/usr/share/tessdata'

# Cargar configuración desde info.py
try:
    from info import BOT_TOKEN, NOMBRE_BOT, VERSION, RESTRINGIR_USO, ADMIN_ID
    TOKEN = BOT_TOKEN
except ImportError:
    print("  ⚠️ No se encontró info.py — usando token directo")
    TOKEN = "9287068233:AAHEygv5VyiINKFCfiXm3yFQbe-UIsDkRAQ"
    NOMBRE_BOT = "KAOS Bot"
    VERSION = "1.1.0"
    RESTRINGIR_USO = False
    ADMIN_ID = ""

# Importar librerías de Telegram
try:
    from telegram import Update, ReplyKeyboardMarkup, ReplyKeyboardRemove, ParseMode
    from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
except ImportError as e:
    print(f"  ❌ Error al importar Telegram: {e}")
    print("     Ejecutá: pip install python-telegram-bot==13.7")
    exit()

# Importar funciones del sistema
from funciones_aux import cargar_datos, guardar_datos, linea, lento

# ─────────── VARIABLES GLOBALES ───────────
MODO_GUARDAR_TEXTO = False
datos_temporales = {}
CARPETA_TEMP = "temp_bot"
os.makedirs(CARPETA_TEMP, exist_ok=True)

# ─────────── FUNCIONES AUXILIARES ───────────
def limpiar_texto(texto):
    """Limpia y normaliza el texto extraído de imágenes"""
    return re.sub(r'\s+', ' ', texto).strip()

def extraer_datos_del_texto(texto):
    """Extrae nombre, cédula, celular y entidad del texto"""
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
    
    # Detectar entidad/empresa
    entidades = ["FINANCIERA", "BANCO", "COOPERATIVA", "CAJA", "EMPRESA", "COMERCIAL"]
    for linea in lineas:
        for ent in entidades:
            if ent in linea.upper():
                datos["informacion_extra"] = linea
                break
        if datos["informacion_extra"]:
            break
    
    # Buscar nombre completo
    patron_nombre = re.compile(r'^([A-ZÁ-Ž][a-zá-ž]+\s+[A-ZÁ-Ž][a-zá-ž\s]{4,})$')
    for linea in lineas:
        if len(linea) > 8 and not any(c.isdigit() for c in linea):
            if patron_nombre.match(linea) or linea.istitle():
                datos["nombre_completo"] = linea
                break
    
    # Buscar cédula/número de identidad
    ci_match = re.search(r'(?:Cta\.|Cta|C\.I|N°|Cédula|CI)[:\s]*([\d\.-]{6,12})', texto, re.IGNORECASE)
    if ci_match:
        datos["numero_cedula"] = re.sub(r'[.\-]', '', ci_match.group(1))
    else:
        solo_nums = re.findall(r'\b\d{6,12}\b', texto)
        if solo_nums:
            datos["numero_cedula"] = solo_nums[0]
    
    # Buscar celular (formato Paraguay: 09XX XXXXXX)
    cel_match = re.findall(r'\b09\d[\d\s-]{7,9}\b', texto)
    if cel_match:
        datos["celular"] = re.sub(r'[\s-]', '', cel_match[0])
    
    return datos

def es_admin(user_id):
    """Verifica si el usuario es administrador"""
    return not RESTRINGIR_USO or str(user_id) == str(ADMIN_ID)

# ─────────── COMANDOS DEL BOT ───────────
def start(update: Update, context: CallbackContext):
    global MODO_GUARDAR_TEXTO, datos_temporales
    MODO_GUARDAR_TEXTO = False
    datos_temporales = {}
    
    update.message.reply_text(
        f"🤖 *Bienvenido a {NOMBRE_BOT}* — v{VERSION}\n\n"
        "Estoy listo para ayudarte a gestionar tus contactos.\n\n"
        "📷 Enviame una imagen y leo los datos automáticamente.\n\n"
        "Escribí /comandos para ver todo lo que puedo hacer.",
        parse_mode=ParseMode.MARKDOWN
    )

def comandos(update: Update, context: CallbackContext):
    """Muestra lista completa de comandos"""
    texto = """
📖 *COMANDOS DISPONIBLES*

📝 — Guardar datos
/1 — Guardar nueva persona paso a paso
/cancelar — Cancelar operación actual

📋 — Ver y buscar
/lista — Ver todas las personas guardadas
/buscar — Buscar por nombre, cédula o celular
/cantidad — Ver total de registros

ℹ️ — Información
/ayuda — Cómo usar este bot
/comandos — Ver esta lista

📷 *Enviame una imagen directamente y extraigo los datos por ti* ✨
    """
    update.message.reply_text(texto, parse_mode=ParseMode.MARKDOWN)

def ayuda(update: Update, context: CallbackContext):
    texto = """
❓ *¿Cómo funciona?*

📷 *Con imágenes:*
1. Enviame una foto o captura de pantalla
2. Yo leo el texto automáticamente
3. Te muestro los datos detectados
4. Respondé: *SÍ* para guardar o *NO* para descartar

✍️ *Con texto:*
- Usa /1 para escribir los datos manualmente paso a paso

🔍 *Para buscar:*
- Usa /buscar y escribí el nombre o número
- Usa /lista para ver todo lo guardado

⚠️ Si algo no sale bien, podés corregirlo antes de guardar. ¡Preguntame cualquier cosa! 😊
    """
    update.message.reply_text(texto, parse_mode=ParseMode.MARKDOWN)

def cmd_uno(update: Update, context: CallbackContext):
    """Inicia modo guardar manual paso a paso"""
    global MODO_GUARDAR_TEXTO, datos_temporales
    
    if RESTRINGIR_USO and not es_admin(update.effective_user.id):
        update.message.reply_text("❌ Solo el administrador puede usar este bot.")
        return
    
    MODO_GUARDAR_TEXTO = True
    datos_temporales = {"paso": 0, "datos": {}}
    update.message.reply_text("📝 *Modo guardar activado*\n\nEscribe el *NOMBRE COMPLETO* de la persona:", parse_mode=ParseMode.MARKDOWN)

def cancelar(update: Update, context: CallbackContext):
    """Cancela cualquier operación en curso"""
    global MODO_GUARDAR_TEXTO, datos_temporales
    MODO_GUARDAR_TEXTO = False
    datos_temporales = {}
    context.user_data.clear()
    update.message.reply_text("❌ Operación cancelada. Escribí /comandos para ver opciones.")

def cantidad(update: Update, context: CallbackContext):
    """Muestra cuántas personas hay guardadas"""
    personas = cargar_datos()
    update.message.reply_text(f"📊 Tenés *{len(personas)}* personas guardadas en total.", parse_mode=ParseMode.MARKDOWN)

def lista(update: Update, context: CallbackContext):
    """Muestra listado completo de personas"""
    personas = cargar_datos()
    
    if not personas:
        update.message.reply_text("📋 Todavía no hay personas guardadas.\nEnviá una imagen o usá /1 para empezar.")
        return
    
    texto = f"📋 *LISTA COMPLETA — {len(personas)} personas*\n\n"
    for idx, p in enumerate(personas, 1):
        nombre = p.get("nombre_completo", "Sin nombre")
        cedula = p.get("numero_cedula", "—")
        celular = p.get("celular", "—")
        estrella = " ⭐" if p.get("favorito") else ""
        texto += f"{idx}. {nombre}{estrella}\n   🆔 {cedula} | 📱 {celular}\n\n"
        
        if len(texto) > 3000:
            update.message.reply_text(texto, parse_mode=ParseMode.MARKDOWN)
            texto = ""
    
    if texto:
        update.message.reply_text(texto, parse_mode=ParseMode.MARKDOWN)

def buscar(update: Update, context: CallbackContext):
    """Inicia búsqueda de personas"""
    context.user_data["esperando_busqueda"] = True
    update.message.reply_text("🔍 Escribe el nombre, cédula o número a buscar:")

# ─────────── PROCESAR IMAGEN ───────────
def recibir_imagen(update: Update, context: CallbackContext):
    """Recibe y procesa una imagen enviada por el usuario"""
    if RESTRINGIR_USO and not es_admin(update.effective_user.id):
        update.message.reply_text("❌ Solo el administrador puede usar este bot.")
        return
    
    mensaje = update.message.reply_text("📷 Recibí la imagen... leyendo datos ⏳")
    
    try:
        foto = update.message.photo[-1].get_file()
        nombre_archivo = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        ruta_imagen = os.path.join(CARPETA_TEMP, nombre_archivo)
        foto.download(ruta_imagen)
        
        imagen = Image.open(ruta_imagen)
        texto_leido = pytesseract.image_to_string(imagen, lang='spa')
        
        os.remove(ruta_imagen)
        
        if not texto_leido.strip():
            mensaje.edit_text("⚠️ No pude leer el texto de la imagen.\nIntentá con otra más clara o usa /1 para escribirlo manualmente.")
            return
        
        datos = extraer_datos_del_texto(texto_leido)
        context.user_data["datos_pendientes"] = datos
        
        resumen = "📋 *DATOS DETECTADOS:*\n\n"
        resumen += f"👤 *Nombre:*   {datos.get('nombre_completo') or 'No detectado'}\n"
        resumen += f"🆔 *Cédula:*   {datos.get('numero_cedula') or 'No detectado'}\n"
        resumen += f"📱 *Celular:*  {datos.get('celular') or 'No detectado'}\n"
        resumen += f"🏷️ *Origen:*   {datos.get('informacion_extra') or 'No detectado'}\n\n"
        resumen += "✅ *¿Guardar esta persona?*\nResponde: *SÍ* o *NO*"
        
        mensaje.edit_text(resumen, parse_mode=ParseMode.MARKDOWN)
        
    except Exception as e:
        mensaje.edit_text(f"❌ Error al procesar la imagen:\n`{str(e)}`\nIntentá nuevamente o usá /1", parse_mode=ParseMode.MARKDOWN)

# ─────────── PROCESAR MENSAJES DE TEXTO ───────────
def recibir_texto(update: Update, context: CallbackContext):
    global MODO_GUARDAR_TEXTO, datos_temporales
    texto = update.message.text.strip()
    
    # Confirmar o rechazar guardado desde imagen
    datos_pendientes = context.user_data.get("datos_pendientes")
    if datos_pendientes:
        if texto.upper() in ["SÍ", "SI", "OK", "GUARDAR", "✓"]:
            personas = cargar_datos()
            personas.append({**datos_pendientes, "favorito": False})
            guardar_datos(personas)
            context.user_data["datos_pendientes"] = None
            update.message.reply_text(
                f"✅ *GUARDADO EXITOSAMENTE* 🎉\n\n"
                f"👤 {datos_pendientes.get('nombre_completo', 'Sin nombre')}\n"
                f"📱 {datos_pendientes.get('celular', '—')}\n\n"
                "Enviame otra imagen o escribí /lista para ver todo.",
                parse_mode=ParseMode.MARKDOWN
            )
        elif texto.upper() in ["NO", "CANCELAR", "N"]:
            context.user_data["datos_pendientes"] = None
            update.message.reply_text("❌ No se guardó. Enviame otra imagen cuando quieras.")
        else:
            update.message.reply_text("🤔 Solo respondé:\n✅ *SÍ* para guardar\n❌ *NO* para cancelar", parse_mode=ParseMode.MARKDOWN)
        return
    
    # Resultados de búsqueda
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
            update.message.reply_text("❌ No se encontraron coincidencias.")
        else:
            respuesta = f"🔍 *Encontré {len(coincidencias)} resultado(s):*\n\n"
            for p in coincidencias:
                respuesta += f"👤 *{p.get('nombre_completo', 'Sin nombre')}*\n"
                respuesta += f"   🆔 {p.get('numero_cedula', '—')} | 📱 {p.get('celular', '—')}\n\n"
            update.message.reply_text(respuesta, parse_mode=ParseMode.MARKDOWN)
        return
    
    # Modo guardar manual paso a paso
    if MODO_GUARDAR_TEXTO:
        paso = datos_temporales.get("paso", 0)
        
        if paso == 0:
            datos_temporales["datos"]["nombre_completo"] = texto
            datos_temporales["paso"] = 1
            update.message.reply_text("✅ Nombre anotado.\nAhora escribe la *CÉDULA / N°:*", parse_mode=ParseMode.MARKDOWN)
        elif paso == 1:
            datos_temporales["datos"]["numero_cedula"] = texto
            datos_temporales["paso"] = 2
            update.message.reply_text("✅ Cédula anotada.\nAhora escribe el *CELULAR:*", parse_mode=ParseMode.MARKDOWN)
        elif paso == 2:
            datos_temporales["datos"]["celular"] = texto
            datos_temporales["paso"] = 3
            update.message.reply_text("✅ Celular anotado.\nInformación adicional (empresa/entidad):", parse_mode=ParseMode.MARKDOWN)
        elif paso == 3:
            datos_temporales["datos"]["informacion_extra"] = texto
            
            p = {
                **datos_temporales["datos"],
                "donde_vive": "", "barrio": "", "ciudad": "", "edad": "", "profesion": "", "favorito": False
            }
            personas = cargar_datos()
            personas.append(p)
            guardar_datos(personas)
            
            MODO_GUARDAR_TEXTO = False
            datos_temporales = {}
            
            update.message.reply_text(
                f"✅ *GUARDADO EXITOSAMENTE* 🎉\n\n"
                f"👤 {p['nombre_completo']}\n"
                f"🆔 {p['numero_cedula']}\n"
                f"📱 {p['celular']}\n"
                f"📝 {p['informacion_extra'] or 'Sin información adicional'}\n\n"
                "Escribí /1 para agregar otra o /lista para ver todo.",
                parse_mode=ParseMode.MARKDOWN
            )
        return
    
    update.message.reply_text("Hola! 👋 Enviame una imagen para leer los datos o escribí /comandos para ver qué puedo hacer.")

# ─────────── INICIAR BOT ───────────
def ejecutar_bot_telegram():
    if not TOKEN or TOKEN == "PON_TU_TOKEN_AQUI":
        linea()
        lento("  ⚠️ No se configuró el Token del Bot.", 0.03)
        lento("     Creá el archivo info.py con tu token de @BotFather", 0.03)
        linea()
        return
    
    updater = Updater(
        TOKEN,
        use_context=True,
        request_kwargs={'read_timeout': 30, 'connect_timeout': 30}
    )
    
    dp = updater.dispatcher
    
    # Comandos
    dp.add_handler(CommandHandler('start', start))
    dp.add_handler(CommandHandler('comandos', comandos))
    dp.add_handler(CommandHandler('ayuda', ayuda))
    dp.add_handler(CommandHandler('1', cmd_uno))
    dp.add_handler(CommandHandler('cancelar', cancelar))
    dp.add_handler(CommandHandler('lista', lista))
    dp.add_handler(CommandHandler('buscar', buscar))
    dp.add_handler(CommandHandler('cantidad', cantidad))
    
    # Mensajes
    dp.add_handler(MessageHandler(Filters.photo, recibir_imagen))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, recibir_texto))
    
    linea()
    lento(f"       🤖 {NOMBRE_BOT} — v{VERSION}", 0.05)
    linea()
    lento("  ✅ Bot iniciado correctamente!", 0.0   
    lento("  💡 Abre Telegram, busca tu bot y escribe /start", 0.03)
    lento("  ⚠️ Presiona Ctrl + C para detenerlo", 0.03)
    linea()
    
    try:
        updater.start_polling()
        updater.idle()
    except KeyboardInterrupt:
        lento("\n  👋 Bot detenido. Volviendo a KAOS...", 0.03)
        time.sleep(0.5)

if __name__ == "__main__":
    ejecutar_bot_telegram()

