#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from funciones_aux import cargar_datos, guardar_datos
from usuarios.gestor import verificar_telegram

async def cmd_nuevo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    ok, nombre = verificar_telegram(uid)
    if not ok:
        await update.message.reply_text("⚠️ Usa /start primero")
        return
    context.user_data["modo"] = "guardar_0"
    context.user_data["temp"] = {"quien_cargo": nombre}
    await update.message.reply_text("📝 Escribe el NOMBRE COMPLETO:")

async def procesar_guardado(update: Update, context: ContextTypes.DEFAULT_TYPE, texto):
    paso = context.user_data.get("modo","")
    temp = context.user_data.get("temp",{})
    
    if paso == "guardar_0":
        temp["nombre_completo"] = texto
        context.user_data["modo"] = "guardar_1"
        await update.message.reply_text("✅ CÉDULA / N°:")
    elif paso == "guardar_1":
        temp["numero_cedula"] = texto
        context.user_data["modo"] = "guardar_2"
        await update.message.reply_text("✅ TELÉFONO:")
    elif paso == "guardar_2":
        temp["celular"] = texto
        context.user_data["modo"] = "guardar_3"
        await update.message.reply_text("✅ DIRECCIÓN:")
    elif paso == "guardar_3":
        temp["direccion"] = texto
        context.user_data["modo"] = "guardar_4"
        await update.message.reply_text("✅ INFORMACIÓN ADICIONAL:")
    elif paso == "guardar_4":
        temp["informacion_extra"] = texto
        temp["favorito"] = False
        temp["fecha_carga"] = __import__("datetime").datetime.now().strftime("%d/%m/%Y %H:%M")
        personas = cargar_datos()
        personas.append(temp)
        guardar_datos(personas)
        context.user_data.clear()
        await update.message.reply_text(f"✅ GUARDADO ✅\n\n👤 {temp['nombre_completo']}\n📱 {temp['celular']}\n\nEscribe /nuevo para otro")
    context.user_data["temp"] = temp
