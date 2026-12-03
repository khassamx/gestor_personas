#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from funciones_aux import cargar_datos
from usuarios.gestor import verificar_telegram

async def cmd_mi_perfil(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    ok, nombre = verificar_telegram(uid)
    if not ok:
        await update.message.reply_text("⚠️ Usa /start primero")
        return
    personas = cargar_datos()
    mis = [p for p in personas if p.get("quien_cargo") == nombre]
    await update.message.reply_text(f"""
👤 TU PERFIL

Usuario: {nombre}
ID Telegram: {uid}
Registros cargados: {len(mis)}
    """)

async def cmd_mis_registros(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    ok, nombre = verificar_telegram(uid)
    if not ok:
        await update.message.reply_text("⚠️ Usa /start primero")
        return
    personas =
