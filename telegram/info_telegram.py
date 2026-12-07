#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configuración del Bot de Telegram
⚠️ NO pongas tokens aquí — usa configurar_tokens.py
"""
import os
import subprocess
from datetime import datetime

# ─────────────────────────────────────────────
# ⚙️ CONFIGURACIÓN GENERAL
# ─────────────────────────────────────────────
NOMBRE_BOT = "KAOS Bot"
TU_ID_TELEGRAM = "8688232119"  # Tu ID de Telegram

# ─────────────────────────────────────────────
# 🔒 CARGAR TOKENS DESDE ARCHIVO SEGURO
# ─────────────────────────────────────────────
try:
    from configurar_tokens import cargar_tokens
    BOT_TOKEN, BOT_SECRETO, TU_ID_TELEGRAM = cargar_tokens()
except:
    BOT_TOKEN = None
    BOT_SECRETO = None
    TU_ID_TELEGRAM = "8688232119"

# ─────────────────────────────────────────────
# 📦 VERSIÓN AUTOMÁTICA
# ─────────────────────────────────────────────
def obtener_version_git():
    """Obtiene el número de commits y la fecha para generar la versión automáticamente"""
    try:
        # Obtener cantidad de commits
        commits = subprocess.check_output(
            ["git", "rev-list", "--count", "HEAD"],
            text=True, stderr=subprocess.DEVNULL
        ).strip()
        
        # Obtener fecha del último cambio
        fecha = subprocess.check_output(
            ["git", "log", "-1", "--format=%cd", "--date=short"],
            text=True, stderr=subprocess.DEVNULL
        ).strip()
        
        # Formatear: Año.Mes.Dia.commits
        if fecha:
            fecha_limpia = fecha.replace("-", ".")
            return f"{fecha_limpia}.{commits}"
    except:
        pass
    
    # Si no hay Git, usar fecha actual
    return datetime.now().strftime("%Y.%m.%d.1")

# Versión que se actualiza automáticamente
VERSION = obtener_version_git()

# ─────────────────────────────────────────────
# 📋 RESUMEN AL INICIAR
# ─────────────────────────────────────────────
if __name__ != "__main__":
    print(f"✅ {NOMBRE_BOT} — Versión {VERSION}")
