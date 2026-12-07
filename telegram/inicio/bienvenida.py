#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bienvenida y Comandos del Bot
Maneja el inicio de sesión, registro y lista de comandos
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from telegram import Update
from telegram.ext import ContextTypes
from usuarios.gestor import verificar_telegram, registrar

# ─────────────────────────────────────────────
# 🚀 COMANDO /start — INICIO / REGISTRO
# ─────────────────────────────────────────────
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    ok, nombre = verificar_telegram(uid)
    
    if ok:
        # ✅ Ya está registrado — Saludo directo
        bienvenido = f"""
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│      ✅ ¡BIENVENIDO DE NUEVO!             │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

  👋 ¡Hola {nombre}! Ya estás conectado.
  Escribe /comandos para ver todas
  las opciones disponibles.

╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│  🚀 KAOS SYSTEM — Gestor de Información   │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
"""
        await update.message.reply_text(bienvenido)
    
    else:
        # 🆕 No está registrado — Pedir nombre
        context.user_data["modo"] = "reg_nombre"
        nuevo = """
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│      🌟 BIENVENIDO A KAOS                 │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

  ¡Hola! Soy tu asistente personal.
  Vamos a configurar tu cuenta 🔐

  ✏️ ¿Cómo te llamas? Escribe tu nombre
  o apodo a continuación:

╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│  Solo tú tendrás acceso a tus datos       │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
"""
        await update.message.reply_text(nuevo)


# ─────────────────────────────────────────────
# 📝 PROCESAR NOMBRE DURANTE EL REGISTRO
# ─────────────────────────────────────────────
async def procesar_registro(update: Update, context: ContextTypes.DEFAULT_TYPE, texto: str):
    """Recibe el nombre y luego pide contraseña"""
    if context.user_data.get("modo") == "reg_nombre":
        # Guardar nombre temporal
        context.user_data["nombre_temp"] = texto
        context.user_data["modo"] = "reg_clave"
        
        pedir_clave = f"""
✅ ¡Hola {texto}! Un gusto conocerte.

🔑 Ahora crea una contraseña para proteger
tu información. Escríbela a continuación:

⚠️ Recuerda guardarla bien, solo tú la sabes.
"""
        await update.message.reply_text(pedir_clave)
        return True
    
    elif context.user_data.get("modo") == "reg_clave":
        # Guardar usuario completo
        nombre = context.user_data.get("nombre_temp", "Usuario")
        uid = str(update.effective_user.id)
        
        exito, mensaje = registrar(nombre, texto, id_telegram=uid)
        
        # Limpiar datos temporales
        context.user_data.pop("modo", None)
        context.user_data.pop("nombre_temp", None)
        
        if exito:
            confirmacion = f"""
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│      ✅ CUENTA CREADA CON ÉXITO           │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

  🎉 ¡Bienvenido {nombre}!
  Tu cuenta está lista y protegida.

  Escribe /comandos para empezar.

╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│  🔒 Tus datos están seguros               │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
"""
            await update.message.reply_text(confirmacion)
        else:
            await update.message.reply_text(mensaje)
        
        return True
    
    return False


# ─────────────────────────────────────────────
# 📋 COMANDO /comandos — LISTA DE OPCIONES
# ─────────────────────────────────────────────
async def comandos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lista = """
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│      📋 TODOS LOS COMANDOS                │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

  🚀 Inicio
  /start      — Iniciar / Bienvenida
  /comandos   — Ver esta lista

  👤 Mi Perfil
  /mi_perfil      — Ver mi perfil
  /mis_registros  — Mis guardados
  /cambiar_clave  — Cambiar contraseña
  /favoritos      — Mis favoritos ⭐

  ✏️ Guardar
  /nuevo      — Registrar persona nueva

  🔍 Buscar
  /buscar     — Buscar por nombre
  /lista      — Ver todos guardados

  📊 Información
  /estadisticas — Datos del sistema

╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│  💡 Escribe el comando que necesites      │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
"""
    await update.message.reply_text(lista)
