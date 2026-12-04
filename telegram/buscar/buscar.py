#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes

async def cmd_buscar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔍 Escribe el nombre para buscar")

async def procesar_busqueda(update: Update, context: ContextTypes.DEFAULT_TYPE, texto: str):
    await update.message.reply_text(f"🔎 Buscando: {texto}")
