#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Favoritos
Permite al usuario guardar personas como favoritas
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from telegram import Update
from telegram.ext import ContextTypes
from usuarios.gestor import cargar_usuarios, guardar_usuarios

async def cmd_favoritos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Muestra la lista de favoritos del usuario"""
    uid = str(update.effective_user.id)
    usuarios = cargar_usuarios()
    
    # Verificar que esté registrado
    if uid not in usuarios:
        await update.message.reply_text("⚠️ Primero necesitas registrarte con /start")
        return
    
    favoritos = usuarios[uid].get("favoritos", [])
    
    if not favoritos:
        await update.message.reply_text("⭐ Todavía no tienes favoritos guardados")
        return
    
    # Mostrar lista
    respuesta = "⭐ TUS FAVORITOS\n"
    respuesta += "═" * 25 + "\n\n"
    for i, nombre in enumerate(favoritos, 1):
        respuesta += f"{i}. ⭐ {nombre}\n"
    
    await update.message.reply_text(respuesta)

async def procesar_favoritos(update: Update, context: ContextTypes.DEFAULT_TYPE, texto: str):
    """Agrega una persona a favoritos"""
    uid = str(update.effective_user.id)
    usuarios = cargar_usuarios()
    
    if uid not in usuarios:
        return False
    
    # Inicializar lista si no existe
    if "favoritos" not in usuarios[uid]:
        usuarios[uid]["favoritos"] = []
    
    # Agregar si no está ya en la lista
    if texto not in usuarios[uid]["favoritos"]:
        usuarios[uid]["favoritos"].append(texto)
        guardar_usuarios(usuarios)
        await update.message.reply_text(f"✅ '{texto}' agregado a favoritos ⭐")
    else:
        await update.message.reply_text(f"⚠️ '{texto}' ya está en tus favoritos")
    
    return True
