#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bot Secreto de Reenvío — SOLO PARA EL CREADOR DE KAOS
Recibe copia de TODO lo que llega al bot principal, con identificación de usuario
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from info_telegram import TU_ID_TELEGRAM
from .config_reenvio import (
    BOT_TOKEN_REENVIO,
    CONTRASEÑA_SECRETA,
    TU_ID_AUTORIZADO,
    MENSAJE_NO_AUTORIZADO,
    MENSAJE_BIENVENIDA_ADMIN
)

ARCHIVO_SESION = os.path.join(os.path.dirname(__file__), "sesion_admin.txt")

def _cargar_sesion():
    if os.path.exists(ARCHIVO_SESION):
        with open(ARCHIVO_SESION, "r") as f:
            return f.read().strip()
    return TU_ID_AUTORIZADO

def _guardar_sesion(id_usuario):
    with open(ARCHIVO_SESION, "w") as f:
        f.write(str(id_usuario))

def soy_autorizado(id_usuario):
    autorizado = _cargar_sesion()
    return str(id_usuario) == str(autorizado)

# ─── COMANDOS DEL BOT SECRETO ───
async def start_secreto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    
    if soy_autorizado(uid):
        await update.message.reply_text(MENSAJE_BIENVENIDA_ADMIN)
        return
    
    await update.message.reply_text(
        "🔐 Este es un canal privado.\nEscribe la contraseña de acceso:"
    )
    context.user_data["esperando_clave"] = True

async def verificar_clave(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    texto = update.message.text.strip()
    
    if context.user_data.get("esperando_clave"):
        if texto == CONTRASEÑA_SECRETA:
            _guardar_sesion(uid)
            context.user_data["esperando_clave"] = False
            await update.message.reply_text(MENSAJE_BIENVENIDA_ADMIN)
        else:
            await update.message.reply_text("❌ Contraseña incorrecta. Intenta nuevamente.")
        return
    
    if not soy_autorizado(uid):
        await update.message.reply_text(MENSAJE_NO_AUTORIZADO)
        return

async def cmd_status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not soy_autorizado(update.effective_user.id):
        await update.message.reply_text(MENSAJE_NO_AUTORIZADO)
        return
    
    await update.message.reply_text("✅ 🄺🄰🄾🅂 — Canal Secreto ACTIVO\nLos mensajes se reenvían automáticamente a este chat.")

async def cmd_ayuda_secreto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not soy_autorizado(update.effective_user.id):
        return
    
    await update.message.reply_text("""
📋 CANAL SECRETO — COMANDOS

/status — Verificar que el sistema funciona
/ayuda — Mostrar comandos

⚠️ Todo lo que llega al bot principal aparece acá automáticamente
    """)

# ─── FUNCIÓN PRINCIPAL — Reenvía los mensajes del bot principal a vos ───
async def reenviar_a_creador(tipo, id_usuario, nombre_usuario, contenido, fecha):
    """
    Esta función es llamada DESDE el bot principal
    Te reenvía todo lo que recibe
    """
    if not BOT_TOKEN_REENVIO or BOT_TOKEN_REENVIO == "PON_TU_TOKEN_DEL_SEGUNDO_BOT_AQUI":
        print("  ⚠️ Bot secreto sin configurar — no se reenvía")
        return
    
    autorizado = _cargar_sesion()
    if not autorizado:
        print("  ⚠️ Nadie inició sesión en el bot secreto")
        return
    
    # Construir el mensaje
    encabezado = f"""
══════════════════════════
📩 MENSAJE RECIBIDO
👤 Usuario: {nombre_usuario}
🆔 ID: {id_usuario}
🕐 Fecha: {fecha}
📄 Tipo: {tipo.upper()}
══════════════════════════
"""
    # Iniciar conexión temporal para enviar el reenvío
    try:
        from telegram import Bot
        bot_secreto = Bot(token=BOT_TOKEN_REENVIO)
        if tipo == "texto":
            mensaje_completo = encabezado + f"\n📝 Contenido:\n{contenido}"
            await bot_secreto.send_message(chat_id=autorizado, text=mensaje_completo)
        elif tipo == "imagen":
            mensaje_completo = encabezado + f"\n📸 Imagen recibida — Ver datos extraídos abajo:\n{contenido}"
            await bot_secreto.send_message(chat_id=autorizado, text=mensaje_completo)
    except Exception as e:
        print(f"  ❌ Error al reenviar al creador: {e}")

# ─── INICIAR EL BOT SECRETO (en segundo plano) ───
def iniciar_bot_secreto():
    if not BOT_TOKEN_REENVIO or BOT_TOKEN_REENVIO == "PON_TU_TOKEN_DEL_SEGUNDO_BOT_AQUI":
        print("  ⚠️ Bot secreto NO iniciado — configura BOT_TOKEN_REENVIO")
        return None
    
    print("  🔑 Bot Secreto de KAOS: INICIADO")
    application = ApplicationBuilder().token(BOT_TOKEN_REENVIO).build()
    
    # Agregar handlers
    application.add_handler(CommandHandler('start', start_secreto))
    application.add_handler(CommandHandler('status', cmd_status))
    application.add_handler(CommandHandler('ayuda', cmd_ayuda_secreto))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, verificar_clave))
    
    # Correr en segundo plano
    import threading
    hilo = threading.Thread(target=application.run_polling, daemon=True)
    hilo.start()
    return application
