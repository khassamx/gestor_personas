#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from configurar_tokens import cargar_tokens
BOT_TOKEN, BOT_TOKEN_REENVIO, TU_ID_TELEGRAM = cargar_tokens()

def iniciar_bot_secreto():
    print("  🔑 Bot secreto listo para reenvío")

async def reenviar_a_creador(tipo, uid, nombre, contenido, fecha):
    print(f"  📨 Reenviado: {fecha} | {nombre} | {tipo}")
