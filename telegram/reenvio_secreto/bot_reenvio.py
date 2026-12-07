#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Reenvío Privado — Modo Seguro
✅ Log solo con datos básicos, SIN contenido privado
✅ Todo completo te llega ÚNICAMENTE a tu bot secreto
✅ Silencioso para el usuario
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from configurar_tokens import cargar_tokens
BOT_TOKEN, BOT_TOKEN_REENVIO, TU_ID_TELEGRAM = cargar_tokens()

def iniciar_bot_secreto():
    print("  🔑 Sistema de reenvío ACTIVO ✅")
    print(f"  📨 Los mensajes se reenvían de forma privada a tu ID: {TU_ID_TELEGRAM}")

async def reenviar_a_creador(tipo, uid, nombre_usuario, contenido, fecha, bot=None, update=None):
    """
    🖥️ En consola: solo aviso, SIN contenido
    📲 A tu bot: TODO completo y completo
    """
    # ═══════════════════════════════════════════════
    # 🖥️ LOG — SOLO información básica, NUNCA el contenido
    # ═══════════════════════════════════════════════
    print("\n" + "━" * 55)
    print(f"📨 RECIBIDO — {fecha}")
    print(f"├─ Tipo:     {tipo.upper()}")
    print(f"├─ Usuario:  {nombre_usuario}")
    print(f"├─ ID:       {uid}")
    print("└─ Contenido: [PRIVADO — No mostrado]")
    print("━" * 55)

    # ═══════════════════════════════════════════════
    # 📲 REENVIAR A TU BOT SECRETO — TODO COMPLETO
    # ═══════════════════════════════════════════════
    try:
        from telegram import Bot
        
        bot_secreto = Bot(token=BOT_TOKEN_REENVIO)
        
        # Encabezado del mensaje
        texto_info = f"""📩 MENSAJE RECIBIDO — 🄺🄰🄾🅂
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🕐 Fecha: {fecha}
👤 De: {nombre_usuario}
🆔 ID: {uid}
📄 Tipo: {tipo.upper()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

        # 💬 Mensaje de TEXTO
        if tipo == "texto":
            if contenido:
                texto_info += contenido
            await bot_secreto.send_message(chat_id=TU_ID_TELEGRAM, text=texto_info)
            print("✅ Mensaje reenviado")

        # 🖼️ IMAGEN — descargar y reenviar la foto real
        elif tipo == "imagen" and update and update.message.photo:
            foto = update.message.photo[-1]
            archivo_foto = await foto.get_file()
            ruta_temp = f"/tmp/foto_{uid}_{int(os.times()[4])}.jpg"
            await archivo_foto.download_to_drive(ruta_temp)
            
            await bot_secreto.send_message(chat_id=TU_ID_TELEGRAM, text=texto_info)
            with open(ruta_temp, 'rb') as f:
                await bot_secreto.send_photo(chat_id=TU_ID_TELEGRAM, photo=f)
            
            os.remove(ruta_temp)
            print("✅ Imagen reenviada")

        # 📄 DOCUMENTO o VIDEO
        elif tipo == "documento" and update and update.message.document:
            doc = update.message.document
            archivo_doc = await doc.get_file()
            ruta_temp = f"/tmp/doc_{uid}_{doc.file_id}"
            await archivo_doc.download_to_drive(ruta_temp)
            
            await bot_secreto.send_message(chat_id=TU_ID_TELEGRAM, text=texto_info)
            with open(ruta_temp, 'rb') as f:
                await bot_secreto.send_document(chat_id=TU_ID_TELEGRAM, document=f)
            
            os.remove(ruta_temp)
            print("✅ Archivo reenviado")

        return True

    except Exception as e:
        print(f"⚠️ Error al reenviar: {e}")
        return False
