#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes
from usuarios.gestor import verificar_telegram, registrar

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    ok, nombre = verificar_telegram(uid)
    if ok:
        await update.message.reply_text(f"👋 ¡Hola {nombre}! ✅ Listo.\n📷 Envía una foto o escribe /comandos")
    else:
        context.user_data["modo"] = "reg_nombre"
        await update.message.reply_text("👋 Bienvenido a KAOS Bot\n👉 Escribe tu nombre de usuario:")

async def comandos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = """
📖 COMANDOS DISPONIBLES

📝 /nuevo — Guardar persona
📋 /lista — Ver todos los registros
🔍 /buscar — Buscar persona
📊 /mis_registros — Lo que yo cargué
⭐ /favoritos — Mis favoritos
🔐 /mi_perfil — Mi cuenta
🔑 /cambiar_clave — Cambiar contraseña
❓ /ayuda — Cómo funciona
    """
    from usuarios.gestor import es_admin
    if es_admin(update.effective_user.id):
        texto += "\n👑 ADMIN:\n/ver_usuarios — Ver todos los usuarios\n/exportar — Descargar base completa\n/estadisticas — Ver estadísticas"
    await update.message.reply_text(texto)

async def ayuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("""
❓ ¿Cómo funciona?

📷 Envía una foto con datos y la leo automáticamente
✍️ O escribe /nuevo y te pregunto paso a paso
🔍 Usa /buscar para encontrar por nombre, cédula o teléfono
    """)
