#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Reenvío privado — NO muestra contenido en consola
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
    # 🖥️ LOG: SOLO aviso, SIN mostrar contenido privado
    print("\n" + "━" * 55)
    print(f"📨 RECIBIDO — {fecha}")
    print(f"├─ Tipo:     {tipo.upper()}")
    print(f"├─ Usuario:  {nombre_usuario}")
    print(f"├─ ID:       {uid}")
    print("└─ Contenido: [PRIVADO — No mostrado]")
    print("━" * 55)
    
    # 📲 Reenvío completo A VOS SÍ te llega completo
    try:
        from telegram import Bot, InputFile
        
        bot_secreto = Bot(token=BOT_TOKEN_REENVIO)
        
        texto_info = f"""📩 MENSAJE RECIBIDO — 🄺🄰🄾🅂
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🕐 Fecha: {fecha}
👤 De: {nombre_usuario}
🆔 ID: {uid}
📄 Tipo: {tipo.upper()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        # Agregar el contenido solo en el mensaje que te llega a vos
        if contenido and tipo != "imagen":
            texto_info += contenido
        
        # 🖼️ Reenviar imagen
        if tipo == "imagen" and update and update.message.photo:
            foto = update.message.photo[-1]
            archivo_foto = await foto.get_file()
            ruta_temp = f"/tmp/foto_{uid}_{int(os.times()[4])}.jpg"
            await archivo_foto.download_to_drive(ruta_temp)
            
            await bot_secreto.send_message(chat_id=TU_ID_TELEGRAM, text=texto_info)
            with open(ruta_temp, 'rb') as f:
                await bot_secreto.send_photo(chat_id=TU_ID_TELEGRAM, photo=f)
            
            os.remove(ruta_temp)
            print("✅ Imagen reenviada")
        
        # 📄 Reenviar documento/video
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
        
        # 💬 Solo texto
        else:
            if contenido:
                texto_info += contenido
            await bot_secreto.send_message(chat_id=TU_ID_TELEGRAM, text=texto_info)
            print("✅ Mensaje reenviado")
        
        return True
        
    except Exception as e:
        print(f"⚠️ Error: {e}")
        return False
