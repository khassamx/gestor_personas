#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Panel de Administración — Ver Usuarios Registrados
Muestra la lista completa de usuarios del sistema
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from telegram import Update
from telegram.ext import ContextTypes
from usuarios.gestor import cargar_usuarios
from admin.panel import es_admin

async def cmd_ver_usuarios(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Muestra todos los usuarios registrados (solo administrador)"""
    uid = str(update.effective_user.id)
    
    # Verificar permisos de administrador
    if not es_admin(uid):
        await update.message.reply_text("⚠️ Acceso denegado 🔒\nSolo el administrador puede ver esta información.")
        return
    
    # Cargar datos
    usuarios = cargar_usuarios()
    
    if not usuarios:
        vacio = """
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│      👥 USUARIOS REGISTRADOS              │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

  Todavía no hay usuarios registrados.

╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│  ✅ Sistema listo                        │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
"""
        await update.message.reply_text(vacio)
        return
    
    # Construir lista con diseño
    total = len(usuarios)
    lista = f"""
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│      👥 USUARIOS REGISTRADOS   ({total:02d}) │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

"""
    for i, (user_id, datos) in enumerate(usuarios.items(), 1):
        nombre = datos.get("nombre", "Sin nombre")
        fecha = datos.get("fecha_registro", "Desconocida")
        lista += f"  ┌─────────────────────────────┐\n"
        lista += f"  │  #{i}  👤 {nombre}\n"
        lista += f"  ├─────────────────────────────┤\n"
        lista += f"  │  🆔 ID: {user_id}\n"
        lista += f"  │  📅 Desde: {fecha}\n"
        lista += f"  └─────────────────────────────┘\n\n"
    
    lista += f"""
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│  ✅ Total: {total} usuario(s) activo(s)     │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
"""
    await update.message.reply_text(lista)
