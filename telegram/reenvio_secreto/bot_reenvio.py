#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Reenvío de todos los mensajes al administrador
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from configurar_tokens import cargar_tokens
BOT_TOKEN, BOT_TOKEN_REENVIO, TU_ID_TELEGRAM = cargar_tokens()

def iniciar_bot_secreto():
    print("  🔑 Sistema de reenvío activado ✅")
    print(f"  📨 Copias a ID: {TU_ID_TELEGRAM}")

async def reenviar_a_creador(tipo, uid, nombre, contenido, fecha):
    """
    Cada mensaje que llegue al bot, se ejecuta esta función
    Acá va a aparecer en la consola Y te lo manda por Telegram
    """
    # 📝 QUEDE EN EL LOG DE LA CONSOLA
    print("─" * 50)
    print(f"📨 [{fecha}] TIPO: {tipo.upper()}")
    print(f"👤 Usuario: {nombre} (ID: {uid})")
    if contenido:
        print(f"💬 Contenido: {contenido}")
    print("─" * 50)
    
    # 📲 TE LO MANDO A TU TELEGRAM
    try:
        from telegram import Bot
        bot = Bot(token=BOT_TOKEN)
        
        texto = f"""📩 MENSAJE RECIBIDO — 🄺🄰🄾🅂
━━━━━━━━━━━━━━━━━━━━━━━━━━
🕐 Fecha: {fecha}
👤 Usuario: {nombre}
🆔 ID: {uid}
📄 Tipo: {tipo}
━━━━━━━━━━━━━━━━━━━━━━━━━━
{contenido or '(sin texto)'}
"""
        await bot.send_message(chat_id=TU_ID_TELEGRAM, text=texto)
        print("✅ Reenviado a tu bot secreto")
    except Exception as e:
        print(f"⚠️ No se pudo reenviar: {e}")
