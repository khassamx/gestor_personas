#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes
from usuarios.gestor import verificar_telegram, registrar

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    ok, nombre = verificar_telegram(uid)
    
    if ok:
        await update.message.reply_text(f"👋 ¡Hola {nombre}! ✅ Ya estás registrado.\nEscribe /comandos para ver las opciones.")
    else:
        # Si NO está registrado, pedir el nombre
        context.user_data["modo"] = "reg_nombre"
        await update.message.reply_text("👋 ¡Bienvenido a 🄺🄰🄾🅂 Bot!\n\n📝 ¿Cómo te llamas? Escribe tu nombre o apodo:")

async def comandos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📋 Comandos:\n/start - Iniciar\n/comandos - Ver lista\n/ayuda - Ayuda")

async def ayuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ℹ️ Escribe lo que necesitas o usa los comandos.")
