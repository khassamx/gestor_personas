#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configuración segura de tokens
Se piden solo la primera vez
"""
import os
import json

ARCHIVO_TOKENS = os.path.join(os.path.dirname(__file__), "..", ".tokens_kaos.json")

def pedir_tokens():
    print("""
╔══════════════════════════════════════════════════════════════╗
║           🄺🄰🄾🅂 — CONFIGURACIÓN DE SEGURIDAD               ║
║      Tus tokens se guardan localmente y NUNCA se suben        ║
║                    a GitHub. ¡Manténlos seguros!             ║
╚══════════════════════════════════════════════════════════════╝
""")
    
    token_principal = input("🤖 Token del BOT PRINCIPAL (para todos los usuarios):\n➤ ").strip()
    token_secreto = input("\n🔑 Token de TU BOT PRIVADO (donde te llegan copias):\n➤ ").strip()
    tu_id = input("\n🆔 Tu ID de Telegram (solo números):\n➤ ").strip()
    
    if not token_principal or not token_secreto or not tu_id:
        print("\n❌ Todos los campos son obligatorios. Intenta nuevamente.")
        return None, None, None
    
    # Guardar en archivo oculto
    datos = {
        "BOT_TOKEN": token_principal,
        "BOT_TOKEN_REENVIO": token_secreto,
        "TU_ID_TELEGRAM": tu_id
    }
    
    with open(ARCHIVO_TOKENS, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)
    
    print("\n✅ ¡Configuración completada con éxito!")
    print("🔒 Tus tokens están guardados de forma segura")
    return token_principal, token_secreto, tu_id

def cargar_tokens():
    """Cargar tokens guardados, o devuelve None si no existen"""
    if not os.path.exists(ARCHIVO_TOKENS):
        return None, None, None
    try:
        with open(ARCHIVO_TOKENS, "r", encoding="utf-8") as f:
            datos = json.load(f)
        return (
            datos.get("BOT_TOKEN"),
            datos.get("BOT_TOKEN_REENVIO"),
            datos.get("TU_ID_TELEGRAM")
        )
    except Exception:
        return None, None, None

def hay_tokens():
    """Verificar si ya está configurado"""
    b1, b2, uid = cargar_tokens()
    return bool(b1 and b2 and uid)
