#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 ¡Bienvenido a 🄺🄰🄾🅂 Bot!\nEscribe /comandos para ver las opciones.")

async def comandos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📋 Comandos:\n/start - Iniciar\n/comandos - Ver lista\n/ayuda - Ayuda")

async def ayuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ℹ️ Escribe lo que necesitas o usa los comandos.")
