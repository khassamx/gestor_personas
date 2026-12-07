#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Guardado Paso a Paso
Guía al usuario paso por paso para registrar una persona
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from telegram import Update
from telegram.ext import ContextTypes
from usuarios.gestor import cargar_usuarios, guardar_usuarios

PASO_NOMBRE = "paso_nombre"
PASO_CELULAR = "paso_celular"
PASO_DIRECCION = "paso_direccion"
PASO_EDAD = "paso_edad"

async def cmd_nuevo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Inicia el proceso de guardado paso a paso"""
    context.user_data["modo"] = PASO_NOMBRE
    context.user_data["datos_nuevo"] = {}
    await update.message.reply_text("📝 Paso 1/4\nEscribe el nombre completo:")

async def procesar_guardado(update: Update, context: ContextTypes.DEFAULT_TYPE, texto: str):
    """Procesa cada paso del formulario"""
    modo = context.user_data.get("modo", "")
    datos = context.user_data.get("datos_nuevo", {})
    uid = str(update.effective_user.id)

    # ── PASO 1: Nombre ──
    if modo == PASO_NOMBRE:
        datos["nombre"] = texto
        context.user_data["modo"] = PASO_CELULAR
        await update.message.reply_text("📱 Paso 2/4\nEscribe el número de celular:")
    
    # ── PASO 2: Celular ──
    elif modo == PASO_CELULAR:
        datos["celular"] = texto
        context.user_data["modo"] = PASO_DIRECCION
        await update.message.reply_text("🏡 Paso 3/4\nEscribe dónde vive:")
    
    # ── PASO 3: Dirección ──
    elif modo == PASO_DIRECCION:
        datos["direccion"] = texto
        context.user_data["modo"] = PASO_EDAD
        await update.message.reply_text("🎂 Paso 4/4\nEscribe la edad:")
    
    # ── PASO 4: Edad y GUARDAR ──
    elif modo == PASO_EDAD:
        datos["edad"] = texto
        
        # Cargar usuarios existentes y agregar el nuevo
        usuarios = cargar_usuarios()
        nuevo_id = f"persona_{len(usuarios) + 1}"
        usuarios[nuevo_id] = {
            "nombre": datos.get("nombre", ""),
            "celular": datos.get("celular", ""),
            "direccion": datos.get("direccion", ""),
            "edad": datos.get("edad", ""),
            "registrado_por": uid
        }
        guardar_usuarios(usuarios)
        
        # Limpiar datos temporales
        context.user_data.clear()
        
        # Confirmar
        resumen = f"""✅ ¡Guardado correctamente!

👤 Nombre:   {datos['nombre']}
📱 Celular:  {datos['celular']}
🏡 Dirección:{datos['direccion']}
🎂 Edad:     {datos['edad']}
"""
        await update.message.reply_text(resumen)
    
    context.user_data["datos_nuevo"] = datos
