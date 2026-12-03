#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Telegram — Se ejecuta automáticamente al iniciar
Se conecta con el main.py principal
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

def ejecutar_bot_telegram():
    from telegram.telegram_comandos import start
    print("  🤖 Bot de Telegram: INICIADO")
    # Acá va todo el código del bot que ya tenés

if __name__ == "__main__":
    ejecutar_bot_telegram()
