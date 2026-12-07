#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Lista — Muestra todas las personas registradas
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from telegram import Update
from telegram.ext import ContextTypes
from usuarios.gestor import cargar_usuarios

async def cmd_lista(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Muestra la lista completa de usuarios registrados"""
    usuarios = cargar_usuarios()
    
    if not usuarios:
        await update.message.reply_text("📋 Todavía no hay personas registradas")
        return
    
    total = len(usuarios)
    respuesta = f"📋 Lista de personas — Total: {total}\n"
    respuesta += "═" * 35 + "\n\n"
    
    for i, (uid, datos) in enumerate(usuarios.items(), 1):
        nombre = datos.get("nombre", "Sin nombre")
        respuesta += f"{i}. 👤 {nombre}\n"
    
    await update.message.reply_text(respuesta)
