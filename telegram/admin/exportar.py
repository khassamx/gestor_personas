#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Exportación de Datos
Permite al administrador exportar toda la información del sistema
"""
import sys
import os
import json
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from telegram import Update, Document
from telegram.ext import ContextTypes
from usuarios.gestor import cargar_usuarios
from cola_mensajes.gestor_cola import obtener_pendientes

# ─── ID DEL ADMINISTRADOR ───
# Reemplazá con tu ID de Telegram
ADMIN_ID = "8688232119"

async def cmd_exportar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Exporta todos los datos del sistema en un archivo JSON"""
    uid = str(update.effective_user.id)
    
    # Verificar que sea el administrador
    if uid != ADMIN_ID:
        await update.message.reply_text("⚠️ Solo el creador puede usar este comando 🔒")
        return
    
    # Mensaje de espera
    await update.message.reply_text("📤 Exportando datos... por favor espera un momento")
    
    # Recopilar todos los datos
    usuarios = cargar_usuarios()
    mensajes = obtener_pendientes()
    
    # Crear estructura completa
    datos_exportar = {
        "fecha_exportacion": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "total_usuarios": len(usuarios),
        "total_mensajes": len(mensajes),
        "usuarios": usuarios,
        "mensajes_recibidos": mensajes
    }
    
    # Crear carpeta de exportación
    carpeta_salida = os.path.join(os.path.dirname(__file__), "exportaciones")
    os.makedirs(carpeta_salida, exist_ok=True)
    
    # Nombre del archivo con fecha
    nombre_archivo = os.path.join(
        carpeta_salida,
        f"KAOS_Export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    )
    
    # Guardar archivo
    try:
        with open(nombre_archivo, "w", encoding="utf-8") as f:
            json.dump(datos_exportar, f, ensure_ascii=False, indent=2)
        
        # Enviar archivo al chat
        with open(nombre_archivo, "rb") as f:
            await update.message.reply_document(
                document=f,
                filename=os.path.basename(nombre_archivo),
                caption=f"""
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│      ✅ EXPORTACIÓN COMPLETADA            │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

  📅 Fecha: {datos_exportar['fecha_exportacion']}
  👤 Usuarios: {datos_exportar['total_usuarios']}
  📨 Mensajes: {datos_exportar['total_mensajes']}

  📎 Archivo adjunto listo para descargar

╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│  ✨ KAOS SYSTEM — Datos Seguros           │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
"""
            )
        
        # Eliminar archivo temporal
        os.remove(nombre_archivo)
    
    except Exception as e:
        await update.message.reply_text(f"""
❌ Error al exportar: {str(e)}
Verifica los permisos e intenta de nuevo.
""")
