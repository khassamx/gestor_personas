#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update, ParseMode
from telegram.ext import CallbackContext
from funciones_aux import cargar_datos, guardar_datos

def start(update: Update, context: CallbackContext):
    context.user_data["modo_guardar"] = False
    context.user_data["datos_paso"] = 0
    update.message.reply_text(
        "🤖 *Bienvenido a KAOS Bot* ✅\n\n"
        "📷 Envía una imagen y leo los datos.\n"
        "Usa /comandos para ver todas las opciones.",
        parse_mode=ParseMode.MARKDOWN
    )

def comandos(update: Update, context: CallbackContext):
    texto = """
📖 *COMANDOS:*

/1 — 📝 Guardar nueva persona paso a paso
/lista — 📋 Ver todos
/buscar — 🔍 Buscar
/cantidad — 📊 Total registros
/cancelar — ❌ Cancelar
/ayuda — ❓ Cómo funciona

📷 Envía una foto directamente y la leo por ti ✨
    """
    update.message.reply_text(texto, parse_mode=ParseMode.MARKDOWN)

def ayuda(update: Update, context: CallbackContext):
    texto = """
❓ *Cómo usar:*

📷 *Con imagen:*
1. Envía una foto con datos
2. Yo la leo automáticamente
3. Te muestro lo que encontré
4. Responde: SÍ para guardar / NO para cancelar

✍️ *Con texto:*
- Usa /1 y te pregunto paso a paso: Nombre → Cédula → Celular → Info extra
- Al final se guarda solo

🔍 *Para buscar:*
- /buscar → escribe nombre, cédula o número
- /lista → ve todo completo
    """
    update.message.reply_text(texto, parse_mode=ParseMode.MARKDOWN)

def cmd_uno(update: Update, context: CallbackContext):
    context.user_data["modo_guardar"] = True
    context.user_data["datos_paso"] = 0
    context.user_data["datos_temp"] = {}
    update.message.reply_text("📝 *Modo guardar activado*\nEscribe el *NOMBRE COMPLETO:*", parse_mode=ParseMode.MARKDOWN)

def cancelar(update: Update, context: CallbackContext):
    context.user_data.clear()
    update.message.reply_text("❌ Cancelado. Escribe /comandos para ver opciones.")

def cantidad(update: Update, context: CallbackContext):
    personas = cargar_datos()
    update.message.reply_text(f"📊 Total: *{len(personas)}* personas", parse_mode=ParseMode.MARKDOWN)

def lista(update: Update, context: CallbackContext):
    personas = cargar_datos()
    if not personas:
        update.message.reply_text("📋 No hay datos guardados todavía.")
        return
    texto = f"📋 *LISTA — {len(personas)} personas*\n\n"
    for i, p in enumerate(personas, 1):
        nombre = p.get("nombre_completo", "Sin nombre")
        ced = p.get("numero_cedula", "—")
        cel = p.get("celular", "—")
        texto += f"{i}. {nombre}\n   🆔 {ced} | 📱 {cel}\n\n"
        if len(texto) > 3000:
            update.message.reply_text(texto, parse_mode=ParseMode.MARKDOWN)
            texto = ""
    if texto:
        update.message.reply_text(texto, parse_mode=ParseMode.MARKDOWN)

def buscar(update: Update, context: CallbackContext):
    context.user_data["esperando_busqueda"] = True
    update.message.reply_text("🔍 Escribe nombre, cédula o celular a buscar:")
