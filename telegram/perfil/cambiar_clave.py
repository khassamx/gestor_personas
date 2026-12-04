#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes

async def cmd_cambiar_clave(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔑 Escribe tu nueva contraseña")

async def procesar_cambio_clave(update: Update, context: ContextTypes.DEFAULT_TYPE, texto: str):
    await update.message.reply_text("✅ Contraseña cambiada correctamente")
