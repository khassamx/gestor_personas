#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Este archivo se ejecuta AUTOMÁTICAMENTE al iniciar KAOS
NO aparece como opción en el menú, arranca en segundo plano
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import time
import re
from datetime import datetime
from PIL import Image
import pytesseract

pytesseract.pytesseract.tesseract_cmd = '/data/data/com.termux/files/usr/bin/tesseract'
os.environ['TESSDATA_PREFIX'] = '/data/data/com.termux/files/usr/share/tessdata'

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

from funciones_aux import cargar_datos, guardar_datos, linea, lento
from telegram.usuarios.gestor_usuarios import (
    registrar_usuario, verificar_por_telegram, cambiar_contraseña, es_admin_telegram
)

try:
    from info_telegram import BOT_TOKEN, NOMBRE_BOT, VERSION
except ImportError:
    print("  ⚠️ Creá info_telegram.py con tu Token")
    BOT_TOKEN = ""
    NOMBRE_BOT = "KAOS Bot"
    VERSION = "2.0.0"

CARPETA_TEMP = os.path.join(os.path.dirname(__file__), "temp_bot")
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
        "quien_cargo": "",
        "fecha_carga": datetime.now().strftime("%d/%m/%Y %H:%M"),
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

# ─── COMANDOS DEL BOT ───
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    registrado, nombre_usuario = verificar_por_telegram(user_id)
    
    if not registrado:
        context.user_data["modo"] = "registro_nombre"
        await update.message.reply_text(
            "👋 ¡Hola! Bienvenido a KAOS Bot\n\n"
            "Parece que eres nuevo. Vamos a registrarte.\n"
            "👉 Escribe un nombre de usuario:"
        )
    else:
        await update.message.reply_text(
            f"👋 ¡Hola {nombre_usuario}! ✅ Ya estás registrado.\n\n"
            "📷 Envía una imagen para guardar datos.\n"
            "Escribe /comandos para ver todo lo que puedo hacer."
        )

async def comandos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    registrado, nombre_usuario = verificar_por_telegram(user_id)
    
    if not registrado:
        await update.message.reply_text("⚠️ Primero regístrate escribiendo /start")
        return
    
    admin = es_admin_telegram(user_id)
    
    texto = """
📖 *COMANDOS DISPONIBLES*

📝 — Datos
/1 — Guardar persona manualmente
/cancelar — Cancelar

📋 — Consultas
/lista — Ver todos los registros
/buscar — Buscar por nombre o número
/cantidad — Total guardado

🔐 — Tu cuenta
/cambiar_clave — Cambiar tu contraseña

📷 Envía una foto directamente y la leo ✨
    """
    if admin:
        texto += "\n👑 *ADMINISTRADOR:*\n/ver_usuarios — Ver todos los usuarios registrados"
    
    await update.message.reply_text(texto)

async def proceso_registro(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Maneja el registro paso a paso"""
    paso = context.user_data.get("modo", "")
    texto = update.message.text.strip()
    user_id = str(update.effective_user.id)
    
    if paso == "registro_nombre":
        context.user_data["usuario_temp"] = texto
        context.user_data["modo"] = "registro_clave"
        await update.message.reply_text("✅ Nombre anotado.\n👉 Ahora crea una contraseña:")
    elif paso == "registro_clave":
        usuario = context.user_data["usuario_temp"]
        ok, msj = registrar_usuario(usuario, texto, user_id)
        context.user_data.clear()
        await update.message.reply_text(
            f"{msj}\n\n✅ Ya puedes usar el bot!\nEnvía una imagen o escribe /comandos"
        )
    else:
        await procesar_datos_del_usuario(update, context)

async def cambiar_clave(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    registrado, nombre_usuario = verificar_por_telegram(user_id)
    if not registrado:
        await update.message.reply_text("⚠️ Primero inicia con /start")
        return
    
    context.user_data["modo"] = "cambiar_clave_actual"
    await update.message.reply_text("🔐 Escribe tu contraseña ACTUAL:")

async def proceso_cambio_clave(update: Update, context: ContextTypes.DEFAULT_TYPE):
    paso = context.user_data.get("modo", "")
    texto = update.message.text.strip()
    user_id = str(update.effective_user.id)
    _, nombre_usuario = verificar_por_telegram(user_id)
    
    if paso == "cambiar_clave_actual":
        context.user_data["clave_actual"] = texto
        context.user_data["modo"] = "cambiar_clave_nueva"
        await update.message.reply_text("✅ Ahora escribe tu NUEVA contraseña:")
    elif paso == "cambiar_clave_nueva":
        ok, msj = cambiar_contraseña(nombre_usuario, context.user_data["clave_actual"], texto)
        context.user_data.clear()
        await update.message.reply_text(msj)

async def cmd_uno(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    registrado, nombre_usuario = verificar_por_telegram(user_id)
    if not registrado:
        await update.message.reply_text("⚠️ Usa /start primero")
        return
    
    context.user_data["modo"] = "guardar_paso_0"
    context.user_data["datos_temp"] = {"quien_cargo": nombre_usuario}
    await update.message.reply_text("📝 Escribe el NOMBRE COMPLETO:")

async def cancelar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text("❌ Cancelado.")

async def cantidad(update: Update, context: ContextTypes.DEFAULT_TYPE):
    personas = cargar_datos()
    await update.message.reply_text(f"📊 Hay {len(personas)} registros guardados.")

async def lista(update: Update, context: ContextTypes.DEFAULT_TYPE):
    personas = cargar_datos()
    if not personas:
        await update.message.reply_text("📋 No hay datos todavía.")
        return
    
    user_id = str(update.effective_user.id)
    admin = es_admin_telegram(user_id)
    _, mi_nombre = verificar_por_telegram(user_id)
    
    texto = f"📋 LISTA — {len(personas)} registros\n\n"
    for i, p in enumerate(personas, 1):
        # Los usuarios normales ven lo que cargaron + suyo
        if not admin and p.get("quien_cargo") != mi_nombre:
            continue
        texto += f"{i}. {p.get('nombre_completo', '—')}\n"
        texto += f"   🆔 {p.get('numero_cedula', '—')} | 📱 {p.get('celular', '—')}\n"
        if admin:
            texto += f"   👤 Cargado por: {p.get('quien_cargo', 'Desconocido')}\n"
        texto += "\n"
        if len(texto) > 3000:
            await update.message.reply_text(texto)
            texto = ""
    if texto:
        await update.message.reply_text(texto)

async def buscar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["modo"] = "buscando"
    await update.message.reply_text("🔍 Escribe nombre, cédula o celular a buscar:")

async def ver_usuarios(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not es_admin_telegram(str(update.effective_user.id)):
        await update.message.reply_text("❌ Solo el creador puede ver esto")
        return
    
    ruta = os.path.join(os.path.dirname(__file__), "usuarios", "usuarios.txt")
    if not os.path.exists(ruta):
        await update.message.reply_text("📋 No hay usuarios registrados todavía.")
        return
    
    with open(ruta, "r", encoding="utf-8") as f:
        contenido = f.read()
    
    if not contenido.strip():
        await update.message.reply_text("📋 Lista de usuarios vacía.")
        return
    
    await update.message.reply_text("👑 LISTA DE USUARIOS:\n\n" + contenido.replace(" | ", " — "))

# ─── PROCESAR IMAGEN ───
async def recibir_imagen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    registrado, nombre_usuario = verificar_por_telegram(user_id)
    if not registrado:
        await update.message.reply_text("⚠️ Usa /start primero para registrarte")
        return
    
    mensaje = await update.message.reply_text("📷 Leyendo imagen... ⏳")
    try:
        foto = await update.effective_message.photo[-1].get_file()
        arch = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
