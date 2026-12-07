#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Cambio de Contraseña
Permite al usuario actualizar su contraseña de forma segura
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from telegram import Update
from telegram.ext import ContextTypes
from usuarios.gestor import cargar_usuarios, guardar_usuarios, _hash

async def cmd_cambiar_clave(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Inicia el proceso de cambio de contraseña"""
    uid = str(update.effective_user.id)
    usuarios = cargar_usuarios()
    
    # Verificar que esté registrado
    if uid not in usuarios:
        await update.message.reply_text("⚠️ Primero necesitas registrarte con /start")
        return
    
    # Pedir nueva contraseña
    context.user_data["modo"] = "esperando_nueva_clave"
    await update.message.reply_text("🔑 Escribe tu NUEVA contraseña:")

async def procesar_cambio_clave(update: Update, context: ContextTypes.DEFAULT_TYPE, texto: str):
    """Guarda la nueva contraseña encriptada"""
    uid = str(update.effective_user.id)
    usuarios = cargar_usuarios()
    
    # Verificar que esté en el modo correcto
    if context.user_data.get("modo") != "esperando_nueva_clave":
        return False
    
    # Validar que no esté vacía
    if len(texto) < 4:
        await update.message.reply_text("⚠️ La contraseña debe tener al menos 4 caracteres.\nEscribe otra:")
        return True
    
    # Actualizar contraseña encriptada
    usuarios[uid]["contraseña_hash"] = _hash(texto)
    guardar_usuarios(usuarios)
    
    # Limpiar modo
    context.user_data.pop("modo", None)
    
    await update.message.reply_text("✅ Contraseña cambiada correctamente.\n🔒 ¡Recuerdala bien!")
    return True
