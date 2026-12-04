#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes

async def cmd_nuevo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📝 Escribe los datos para guardar una persona")

async def procesar_guardado(update: Update, context: ContextTypes.DEFAULT_TYPE, texto: str):
    await update.message.reply_text(f"✅ Recibido: {texto}")
