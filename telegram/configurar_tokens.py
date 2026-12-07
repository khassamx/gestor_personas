#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configuración Segura de Tokens — KAOS System
Solicita y guarda los tokens SOLO la primera vez
El archivo de tokens NUNCA se sube a GitHub
"""
import os
import json

# Ruta donde se guardarán los tokens (archivo oculto)
ARCHIVO_TOKENS = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    ".tokens_kaos.json"
)

def tokens_existen():
    """Verifica si ya existen tokens guardados"""
    return os.path.exists(ARCHIVO_TOKENS)

def cargar_tokens():
    """Lee los tokens desde el archivo seguro"""
    if not tokens_existen():
        return None, None, None
    try:
        with open(ARCHIVO_TOKENS, "r", encoding="utf-8") as f:
            datos = json.load(f)
        return (
            datos.get("bot_principal", ""),
            datos.get("bot_secreto", ""),
            datos.get("id_admin", "")
        )
    except Exception as e:
        print(f"⚠️ Error al leer tokens: {e}")
        return None, None, None

def pedir_tokens():
    """Solicita los tokens al usuario y los guarda de forma segura"""
    os.system("clear")
    print("""
══════════════════════════════════════════════════
           🄺🄰🄾🅂  —  CONFIGURACIÓN SEGURA
══════════════════════════════════════════════════

  🔒 Tus tokens se guardan LOCALMENTE en este dispositivo
  y NUNCA se suben a GitHub. ¡Manténlos seguros!

  Solo verás esta pantalla UNA VEZ.
  Si necesitas cambiarlos, borra el archivo:
  .tokens_kaos.json y reinicia el sistema.

══════════════════════════════════════════════════
""")
    
    token_principal = input("🤖 Token del BOT PRINCIPAL (para todos los usuarios):\n➤ ").strip()
    print()
    token_secreto = input("🔑 Token de TU BOT PRIVADO (donde te llegan copias):\n➤ ").strip()
    print()
    id_admin = input("🆔 Tu ID de Telegram (solo números):\n➤ ").strip()
    
    # Validaciones básicas
    if not token_principal or not token_secreto or not id_admin:
        print("\n❌ Todos los campos son obligatorios. Intenta de nuevo.\n")
        return None, None, None
    
    # Guardar en archivo JSON
    datos = {
        "bot_principal": token_principal,
        "bot_secreto": token_secreto,
        "id_admin": id_admin
    }
    
    try:
        with open(ARCHIVO_TOKENS, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        
        # Marcar como archivo oculto en sistemas tipo Unix
        try:
            os.chmod(ARCHIVO_TOKENS, 0o600)  # Solo el dueño puede leer/escribir
        except:
            pass
        
        os.system("clear")
        print("""
══════════════════════════════════════════════════
                ✅ CONFIGURACIÓN COMPLETADA
══════════════════════════════════════════════════

  🤖 Bot Principal: ✅ Listo
  🔑 Bot Privado:   ✅ Listo
  👤 Administrador: ✅ Listo

  🔒 Tus tokens están guardados de forma segura
  ✨ Iniciando el sistema...

══════════════════════════════════════════════════
""")
        return token_principal, token_secreto, id_admin
    
    except Exception as e:
        print(f"\n❌ Error al guardar: {e}\n")
        return None, None, None

def obtener_tokens():
    """Función principal: devuelve los tokens, pidiéndolos si es necesario"""
    if tokens_existen():
        return cargar_tokens()
    else:
        return pedir_tokens()

# Ejecutar directamente solo si se corre este archivo
if __name__ == "__main__":
    obtener_tokens()
