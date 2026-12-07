#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Búsqueda de personas
Busca en el archivo de usuarios registrados
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from telegram import Update
from telegram.ext import ContextTypes
from usuarios.gestor import cargar_usuarios

async def cmd_buscar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Inicia el modo de búsqueda"""
    await update.message.reply_text("🔍 Escribe el nombre o parte del nombre para buscar:")

async def procesar_busqueda(update: Update, context: ContextTypes.DEFAULT_TYPE, texto: str):
    """Realiza la búsqueda y muestra resultados"""
    usuarios = cargar_usuarios()
    resultados = []
    
    # Buscar coincidencias
    for uid, datos in usuarios.items():
        nombre = datos.get("nombre", "").lower()
        if texto.lower() in nombre:
            resultados.append((uid, datos))
    
    if not resultados:
        await update.message.reply_text("❌ No se encontraron personas con ese nombre")
        return
    
    # Mostrar resultados
    if len(resultados) == 1:
        uid, datos = resultados[0]
        respuesta = f"""✅ Encontrado:
👤 Nombre: {datos.get('nombre', 'Desconocido')}
🆔 ID: {uid}
"""
        await update.message.reply_text(respuesta)
    else:
        respuesta = f"📋 Se encontraron {len(resultados)} resultado(s):\n\n"
        for i, (uid, datos) in enumerate(resultados, 1):
            respuesta += f"{i}. 👤 {datos.get('nombre', 'Desconocido')}\n"
        await update.message.reply_text(respuesta)
