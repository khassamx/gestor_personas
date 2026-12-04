#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Reenvío al Administrador
Reenvía texto, imágenes y documentos completos
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from configurar_tokens import cargar_tokens
BOT_TOKEN, BOT_TOKEN_REENVIO, TU_ID_TELEGRAM = cargar_tokens()

def iniciar_bot_secreto():
    print("  🔑 Sistema de reenvío ACTIVO ✅")
    print(f"  📨 Los mensajes se reenvían a tu ID: {TU_ID_TELEGRAM}")

async def reenviar_a_creador(tipo, uid, nombre_usuario, contenido, fecha, bot=None, update=None):
    """
    Reenvía TODO: texto, fotos, documentos
    """
    # 🖥️ Mostrar en consola
    print("\n" + "━" * 55)
    print(f"📨 MENSAJE RECIBIDO — {fecha}")
    print(f"├─ Tipo:     {tipo.upper()}")
    print(f"├─ Usuario:  {nombre_usuario}")
    print(f"├─ ID:       {uid}")
    if contenido:
        print(f"└─ Contenido: {contenido}")
    else:
        print("└─ Contenido: (sin texto)")
    print("━" * 55)
    
    # 📲 Reenviar a tu bot secreto
    try:
        from telegram import Bot, InputFile
        
        bot_secreto = Bot(token=BOT_TOKEN_REENVIO)
        
        # Texto informativo
        texto_info = f"""📩 MENSAJE RECIBIDO — 🄺🄰🄾🅂
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🕐 Fecha: {fecha}
👤 De: {nombre_usuario}
🆔 ID: {uid}
📄 Tipo: {tipo.upper()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{contenido or ''}
"""
        
        # 🖼️ Si es IMAGEN → descargar y reenviar la foto real
        if tipo == "imagen" and update and update.message.photo:
            # Obtener la foto más grande
            foto = update.message.photo[-1]
            archivo_foto = await foto.get_file()
            
            # Descargar temporalmente
            ruta_temp = f"/tmp/foto_{uid}_{int(os.times()[4])}.jpg"
            await archivo_foto.download_to_drive(ruta_temp)
            
            # Primero enviar el texto
            await bot_secreto.send_message(chat_id=TU_ID_TELEGRAM, text=texto_info)
            
            # Luego enviar la imagen real
            with open(ruta_temp, 'rb') as f:
                await bot_secreto.send_photo(chat_id=TU_ID_TELEGRAM, photo=f)
            
            # Borrar archivo temporal
            os.remove(ruta_temp)
            print("✅ Imagen reenviada con éxito")
        
        # 📄 Si es DOCUMENTO
        elif tipo == "documento" and update and update.message.document:
            doc = update.message.document
            archivo_doc = await doc.get_file()
            ruta_temp = f"/tmp/doc_{uid}_{doc.file_name}"
            await archivo_doc.download_to_drive(ruta_temp)
            
            await bot_secreto.send_message(chat_id=TU_ID_TELEGRAM, text=texto_info)
            with open(ruta_temp, 'rb') as f:
                await bot_secreto.send_document(chat_id=TU_ID_TELEGRAM, document=f)
            
            os.remove(ruta_temp)
            print("✅ Documento reenviado con éxito")
        
        # 💬 Si es solo TEXTO
        else:
            await bot_secreto.send_message(chat_id=TU_ID_TELEGRAM, text=texto_info)
            print("✅ Texto reenviado con éxito")
        
        return True
        
    except Exception as e:
        print(f"⚠️ Error al reenviar: {e}")
        return False
