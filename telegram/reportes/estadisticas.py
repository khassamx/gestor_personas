#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Estadísticas
Muestra datos generales del sistema
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from telegram import Update
from telegram.ext import ContextTypes
from usuarios.gestor import cargar_usuarios
from cola_mensajes.gestor_cola import obtener_pendientes
from datetime import datetime

async def cmd_estadisticas(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Muestra las estadísticas del sistema"""
    # Cargar datos
    usuarios = cargar_usuarios()
    pendientes = obtener_pendientes()
    
    # Calcular datos
    total_usuarios = len(usuarios)
    total_pendientes = len(pendientes)
    
    # Contar mensajes por tipo
    mensajes_por_tipo = {}
    for m in pendientes:
        tipo = m.get("tipo", "desconocido").upper()
        mensajes_por_tipo[tipo] = mensajes_por_tipo.get(tipo, 0) + 1
    
    # Construir mensaje
    ahora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    
    respuesta = f"""📊 ESTADÍSTICAS DEL SISTEMA
══════════════════════════════
🕐 Actualizado: {ahora}

👤 Usuarios registrados: {total_usuarios}
📨 Mensajes recibidos: {total_pendientes}
"""
    
    # Agregar desglose por tipo si hay mensajes
    if mensajes_por_tipo:
        respuesta += "\n📋 Por tipo:\n"
        for tipo, cantidad in mensajes_por_tipo.items():
            emoji = "💬" if tipo == "TEXTO" else "📸" if tipo == "IMAGEN" else "📄"
            respuesta += f"  {emoji} {tipo}: {cantidad}\n"
    
    respuesta += "\n✅ Sistema funcionando correctamente"
    
    await update.message.reply_text(respuesta)
