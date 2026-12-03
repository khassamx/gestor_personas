#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from funciones_aux import cargar_datos
from usuarios.gestor import verificar_telegram, es_admin

async def cmd_buscar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    if not verificar_telegram(uid)[0]:
        await update.message.reply_text("⚠️ Usa /start primero")
        return
    context.user_data["modo"] = "buscando"
    await update.message.reply_text("🔍 Escribe nombre, cédula o teléfono a buscar:")

async def procesar_busqueda(update: Update, context: ContextTypes.DEFAULT_TYPE, texto):
    uid = str(update.effective_user.id)
    ok, mi_nombre = verificar_telegram(uid)
    admin = es_admin(update.effective_user.id)
    termino = texto.lower()
    personas = cargar_datos()
    res = []
    for p in personas:
        if not admin and p.get("quien_cargo") != mi_nombre:
            continue
        if (termino in p.get("nombre_completo","").lower() or
            termino in p.get("numero_cedula","").lower() or
            termino in p.get("celular","").lower()):
            res.append(p)
    context.user_data["modo"] = ""
    if not res:
        await update.message.reply_text("❌ No encontrado")
        return
    msj = f"🔍 Encontré {len(res)} resultado(s):\n\n"
    for p in res:
        msj += f"👤 {p.get('nombre_completo','—')}\n🆔 {p.get('numero_cedula','—')}\n📱 {p.get('celular','—')}\n📝 {p.get('informacion_extra','—')}\n\n"
    await update.message.reply_text(msj)
