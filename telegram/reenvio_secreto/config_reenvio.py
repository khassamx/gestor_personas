#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configuración del Bot Secreto de KAOS
Este bot reenvía TODO lo que recibe el bot principal A SOLO VOS
"""

# ─── CONFIGURACIÓN ───
BOT_TOKEN_REENVIO = "PON_TU_TOKEN_DEL_SEGUNDO_BOT_AQUI"

# Tu contraseña secreta para iniciar sesión en este bot
CONTRASEÑA_SECRETA = "KAOS2026"  # ← Cambiala por la tuya

# Tu ID de Telegram (una vez que inicies sesión con la contraseña, se guarda acá)
TU_ID_AUTORIZADO = ""

# Si usás contraseña, no necesitas escribir tu ID acá, lo hacés desde Telegram

# ─── MENSAJES PERSONALIZADOS ───
MENSAJE_NO_AUTORIZADO = "🔒 ACCESO DENEGADO\nEste es un canal privado de KAOS. No comparta este bot con nadie."
MENSAJE_BIENVENIDA_ADMIN = """
🔑 ACCESO CONCEDIDO — Bienvenido al Panel Secreto de KAOS

📡 A partir de ahora, TODOS los mensajes, imágenes y datos que lleguen al bot principal te llegarán acá automáticamente.

Comandos disponibles:
/status — Ver estado de conexión
/ultimos — Ver últimos 10 mensajes recibidos
/limpiar — Limpiar cola de mensajes
/ayuda — Mostrar esta ayuda
"""
