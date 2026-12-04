#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Reenvío al Administrador
Todo lo que llega al bot principal se reenvía a tu bot privado
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from configurar_tokens import cargar_tokens
BOT_TOKEN, BOT_TOKEN_REENVIO, TU_ID_TELEGRAM = cargar_tokens()

def iniciar_bot_secreto():
    """Inicializar el sistema de reenvío"""
    print("  🔑 Sistema de reenvío ACTIVO ✅")
    print(f"  📨 Los mensajes se reenvían a tu ID: {TU_ID_TELEGRAM}")

async def reenviar_a_creador(tipo, uid, nombre_usuario, contenido, fecha):
    """
    Cada mensaje que llega al bot principal pasa por acá:
    1️⃣ Se muestra en la consola de Termux
    2️⃣ Se reenvía a tu bot privado en Telegram
    """
    # ═══════════════════════════════════════════════
    # 🖥️ PARTE 1: MOSTRAR EN CONSOLA (LOG)
    # ═══════════════════════════════════════════════
    print("\n" + "━" * 55)
    print(f"📨 MENSAJE RECIBIDO — {fecha}")
    print(f"├─ Tipo:     {tipo.upper()}")
    print(f"├─ Usuario:  {nombre_usuario}")
    print(f"├─ ID:       {uid}")
    if contenido:
        print(f"└─ Contenido: {contenido}")
    else:
        print("└─ Contenido: (vacío)")
    print("━" * 55)
    
    # ═══════════════════════════════════════════════
    # 📲 PARTE 2: REENVIAR A TU BOT PRIVADO
    # ═══════════════════════════════════════════════
    try:
        from telegram import Bot
        
        # Usamos TU BOT SECRETO para reenviarte el mensaje
        bot_secreto = Bot(token=BOT_TOKEN_REENVIO)
        
        # Texto formateado bonito
        texto = f"""📩 MENSAJE RECIBIDO — 🄺🄰🄾🅂
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🕐 Fecha: {fecha}
👤 De: {nombre_usuario}
🆔 ID: {uid}
📄 Tipo: {tipo.upper()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{contenido or '(Sin texto)'}
"""
        
        # Enviar a TU bot secreto
        await bot_secreto.send_message(chat_id=TU_ID_TELEGRAM, text=texto)
        print("✅ Reenviado a tu bot secreto ✅")
        return True
        
    except Exception as e:
        print(f"⚠️ No se pudo reenviar: {e}")
        print("💡 Verificá:")
        print("   • Que el token del bot secreto sea correcto")
        print("   • Que tu ID de Telegram sea correcto")
        return False
