#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configuración segura de tokens
Se piden al iniciar y se guardan en un archivo local
"""
import os
import json

ARCHIVO_TOKENS = os.path.join(os.path.dirname(__file__), "..", ".tokens_kaos.json")
ARCHIVO_INFO = os.path.join(os.path.dirname(__file__), "info_telegram.py")

def pedir_tokens():
    print("""
╔══════════════════════════════════════════════════════════════╗
║           🄺🄰🄾🅂 — CONFIGURACIÓN DE TOKENS                   ║
║      Solo se pide la primera vez. Tus datos se guardan        ║
║             de forma segura, NO se suben a GitHub.            ║
╚══════════════════════════════════════════════════════════════╝
""")
    
    token_principal = input("🤖 Token del BOT PRINCIPAL (para los usuarios):\n➤ ").strip()
    token_secreto = input("\n🔑 Token de TU BOT SECRETO (donde te llegan los mensajes):\n➤ ").strip()
    tu_id = input("\n🆔 Tu ID de Telegram (número):\n➤ ").strip()
    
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
    
    # Crear info_telegram.py automáticamente
    with open(ARCHIVO_INFO, "w", encoding="utf-8") as f:
        f.write(f'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configuración de KAOS Bot
Generado automáticamente — NO editar a mano
"""
BOT_TOKEN = "{token_principal}"
BOT_TOKEN_REENVIO = "{token_secreto}"
TU_ID_TELEGRAM = "{tu_id}"
NOMBRE_BOT = "KAOS Bot"
''')
    
    print("\n✅ ¡Configuración completada!")
    print(f"📝 Archivo guardado en: {ARCHIVO_TOKENS}")
    return token_principal, token_secreto, tu_id

def cargar_tokens():
    """Cargar tokens sin pedir si ya están guardados"""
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
    """Verificar si ya están configurados"""
    b1, b2, uid = cargar_tokens()
    return bool(b1 and b2 and uid)
