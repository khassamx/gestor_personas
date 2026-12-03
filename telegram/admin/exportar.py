#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
from telegram import Update
from telegram.ext import ContextTypes
from .panel import es_admin
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from funciones_aux import ARCHIVO_DATOS

async def cmd_exportar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not es_admin(update.effective_user.id):
        await update.message.reply_text("❌ Sin permiso")
        return
    if not os.path.exists(ARCHIVO_DATOS):
        await update.message.reply_text("📋 No hay datos para exportar")
        return
    await update.message.reply_document(
        document=open(ARCHIVO_DATOS, "rb"),
        caption="✅ Base de datos completa — KAOS"
    )
