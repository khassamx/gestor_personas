#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes

async def cmd_lista(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📋 Aquí aparecerá la lista de personas")
