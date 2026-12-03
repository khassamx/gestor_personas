#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from funciones_aux import cargar_datos
from admin.panel import es_admin

async def cmd_estadisticas(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not es_admin(update.effective_user.id):
        await update.message.reply_text("❌ Sin permiso")
        return
    personas = cargar_datos()
    await update.message.reply_text(f"""
📊 ESTADÍSTICAS DEL SISTEMA

Total registros: {len(personas)}
    """)
