#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes

async def cmd_favoritos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("⭐ Tus favoritos aparecerán aquí")

async def procesar_favoritos(update: Update, context: ContextTypes.DEFAULT_TYPE, texto: str):
    await update.message.reply_text("✅ Agregado a favoritos")
