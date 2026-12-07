#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Mi Perfil y Mis Registros — Diseño estilo tarjeta/web
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from telegram import Update
from telegram.ext import ContextTypes
from usuarios.gestor import cargar_usuarios
from datetime import datetime

# ─────────────────────────────────────────────
# 📋 MI PERFIL
# ─────────────────────────────────────────────
async def cmd_mi_perfil(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Muestra el perfil del usuario con diseño elegante"""
    uid = str(update.effective_user.id)
    usuarios = cargar_usuarios()
    
    if uid not in usuarios:
        await update.message.reply_text("⚠️ Primero necesitas registrarte con /start")
        return
    
    datos = usuarios[uid]
    nombre = datos.get("nombre", "Sin nombre")
    fecha_registro = datos.get("fecha_registro", "Desconocida")
    favoritos = len(datos.get("favoritos", []))
    
    perfil = f"""
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│           👤  MI PERFIL                  │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

  📛 Nombre:
     {nombre}

  🆔 ID de Usuario:
     {uid}

  📅 Miembro desde:
     {fecha_registro}

  ⭐ Favoritos guardados:
     {favoritos}

╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│  💡 Usa /cambiar_clave para actualizar   │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
"""
    await update.message.reply_text(perfil)


# ─────────────────────────────────────────────
# 📂 MIS REGISTROS
# ─────────────────────────────────────────────
async def cmd_mis_registros(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Muestra todas las personas que el usuario ha registrado"""
    uid = str(update.effective_user.id)
    usuarios = cargar_usuarios()
    
    # Cargar todos los registros donde el usuario es el creador
    mis_registros = []
    for registro_id, datos in usuarios.items():
        if datos.get("registrado_por") == uid:
            mis_registros.append((registro_id, datos))
    
    if not mis_registros:
        vacio = """
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│      📂 MIS REGISTROS                    │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

  Todavía no has guardado ninguna persona.
  
  ✏️ Usa /nuevo para agregar tu primer
     registro.

╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│  ¡Empieza a guardar ahora! ✨            │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
"""
        await update.message.reply_text(vacio)
        return
    
    # Construir lista con diseño
    total = len(mis_registros)
    texto = f"""
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│      📂 MIS REGISTROS   ({total})        │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

"""
    for i, (reg_id, datos) in enumerate(mis_registros, 1):
        nombre = datos.get("nombre", "Sin nombre")
        celular = datos.get("celular", "—")
        direccion = datos.get("direccion", "—")
        edad = datos.get("edad", "—")
        
        texto += f"  ┌─────────────────────────────┐\n"
        texto += f"  │  #{i}  👤 {nombre}\n"
        texto += f"  ├─────────────────────────────┤\n"
        texto += f"  │  📱 {celular}\n"
        texto += f"  │  🏡 {direccion}\n"
        texto += f"  │  🎂 {edad} años\n"
        texto += f"  └─────────────────────────────┘\n\n"
    
    texto += """
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│  ✅ Total: {} registro(s) guardado(s)    │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
""".format(total)
    
    await update.message.reply_text(texto)
