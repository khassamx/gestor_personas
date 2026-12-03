#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes
from usuarios.gestor import listar_todos
from .panel import es_admin

async def cmd_ver_usuarios(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not es_admin(update.effective_user.id):
        await update.message.reply_text("❌ Solo el creador puede ver esto")
        return
    contenido = listar_todos()
    if not contenido.strip():
        await update.message.reply_text("📋 No hay usuarios registrados todavía")
        return
    await update.message.reply_text("👑 LISTA DE USUARIOS:\n\n" + contenido.replace(" | ", " — "))
