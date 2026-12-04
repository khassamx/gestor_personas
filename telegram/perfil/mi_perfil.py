#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes

async def cmd_mi_perfil(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👤 Aquí está tu perfil")

async def cmd_mis_registros(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📂 Tus registros aparecerán aquí")
