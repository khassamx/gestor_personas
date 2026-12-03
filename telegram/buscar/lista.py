#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from funciones_aux import cargar_datos
from usuarios.gestor import verificar_telegram, es_admin

async def cmd_lista(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    ok, mi_nombre = verificar_telegram(uid)
    if not ok:
        await update.message.reply_text("⚠️ Usa /start primero")
        return
    admin = es_admin(update.effective_user.id)
    personas = cargar_datos()
    if not personas:
        await update.message.reply_text("📋 Sin registros todavía")
        return
    msj = f"📋 LISTA — {len(personas)} registros\n\n"
    cont = 0
    for p in personas:
        if not admin and p.get("quien_cargo") != mi_nombre:
            continue
        cont += 1
        msj += f"{cont}. {p.get('nombre_completo','—')} | 📱 {p.get('celular','—')}\n"
        if len(msj) > 3500:
            await update.message.reply_text(msj)
            msj = ""
    if msj:
        await update.message.reply_text(msj)
