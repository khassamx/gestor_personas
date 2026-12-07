#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configuración Segura de Tokens — KAOS System
Solicita y guarda los tokens SOLO la primera vez
Valida que todos los campos estén completos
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

# Alias para compatibilidad con main_telegram
def hay_tokens():
    return tokens_existen()

def cargar_tokens():
    """Lee los tokens desde el archivo seguro"""
    if not tokens_existen():
        return None, None, None
    try:
        with open(ARCHIVO_TOKENS, "r", encoding="utf-8") as f:
            datos = json.load(f)
        return (
            datos.get("bot_principal", "").strip(),
            datos.get("bot_secreto", "").strip(),
            datos.get("id_admin", "").strip()
        )
    except Exception as e:
        print(f"⚠️ Error al leer tokens: {e}")
        return None, None, None

def validar_token(token):
    """Verifica que el token tenga el formato correcto"""
    if not token:
        return False
    if ":" not in token:
        return False
    partes = token.split(":")
    if len(partes[0]) < 5:  # La parte numérica debe tener varios dígitos
        return False
    return True

def validar_id(id_telegram):
    """Verifica que el ID sea solo números"""
    if not id_telegram:
        return False
    return id_telegram.isdigit() and len(id_telegram) >= 5

def pedir_tokens():
    """Solicita los tokens al usuario con validación"""
    os.system("clear")
    print("""
══════════════════════════════════════════════════
           🄺🄰🄾🅂  —  CONFIGURACIÓN SEGURA
══════════════════════════════════════════════════

  🔒 Tus tokens se guardan LOCALMENTE en este dispositivo
  y NUNCA se suben a GitHub. ¡Manténlos seguros!

══════════════════════════════════════════════════
""")
    
    # Token del bot principal
    while True:
        token_principal = input("🤖 Token del BOT PRINCIPAL:\n➤ ").strip()
        if validar_token(token_principal):
            break
        print("❌ Formato incorrecto. Debe ser algo como: 123456:ABCdeFg...\n")
    
    print()
    
    # Token del bot secreto
    while True:
        token_secreto = input("🔑 Token de TU BOT PRIVADO:\n➤ ").strip()
        if validar_token(token_secreto):
            break
        print("❌ Formato incorrecto. Debe ser algo como: 123456:ABCdeFg...\n")
    
    print()
    
    # ID del administrador
    while True:
        id_admin = input("🆔 Tu ID de Telegram (solo números):\n➤ ").strip()
        if validar_id(id_admin):
            break
        print("❌ Solo escribe números, sin espacios ni letras.\n")
    
    # Guardar en archivo JSON
    datos = {
        "bot_principal": token_principal,
        "bot_secreto": token_secreto,
        "id_admin": id_admin
    }
    
    try:
        with open(ARCHIVO_TOKENS, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        
        # Proteger el archivo (solo lectura/escritura para el dueño)
        try:
            os.chmod(ARCHIVO_TOKENS, 0o600)
        except:
            pass
        
        os.system("clear")
        print(f"""
══════════════════════════════════════════════════
                ✅ CONFIGURACIÓN COMPLETADA
══════════════════════════════════════════════════

  🤖 Bot Principal: ✅ Guardado
  🔑 Bot Privado:   ✅ Guardado
  👤 Administrador: {id_admin} ✅ Guardado

  🔒 Tus datos están seguros
  ✨ Iniciando el sistema...

══════════════════════════════════════════════════
""")
        return token_principal, token_secreto, id_admin
    
    except Exception as e:
        print(f"\n❌ Error al guardar: {e}\n")
        return None, None, None

def obtener_tokens():
    """Función principal: devuelve los tokens"""
    if tokens_existen():
        return cargar_tokens()
    else:
        return pedir_tokens()

if __name__ == "__main__":
    obtener_tokens()
