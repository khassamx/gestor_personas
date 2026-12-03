#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from info import BOT_TOKEN, NOMBRE_BOT, VERSION
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
from telegram_comandos import start, comandos, ayuda, cmd_uno, cancelar, cantidad, lista, buscar
from telegram_procesar import recibir_imagen, procesar_respuesta_texto
from funciones_aux import linea, lento

TOKEN = BOT_TOKEN

def ejecutar_bot_telegram():
    if not TOKEN:
        linea()
        lento("  ⚠️ Token no configurado en info.py", 0.03)
        return
    
    updater = Updater(TOKEN, use_context=True, request_kwargs={'read_timeout': 30, 'connect_timeout': 30})
    dp = updater.dispatcher
    
    dp.add_handler(CommandHandler('start', start))
    dp.add_handler(CommandHandler('comandos', comandos))
    dp.add_handler(CommandHandler('ayuda', ayuda))
    dp.add_handler(CommandHandler('1', cmd_uno))
    dp.add_handler(CommandHandler('cancelar', cancelar))
    dp.add_handler(CommandHandler('cantidad', cantidad))
    dp.add_handler(CommandHandler('lista', lista))
    dp.add_handler(CommandHandler('buscar', buscar))
    
    dp.add_handler(MessageHandler(Filters.photo, recibir_imagen))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, procesar_respuesta_texto))
    
    linea()
    lento(f"       🤖 {NOMBRE_BOT} — v{VERSION}", 0.05)
    linea()
    lento("  ✅ Bot iniciado!", 0.05)
    lento("  💡 Abre Telegram → busca tu bot → escribe /start", 0.03)
    lento("  ⚠️ Ctrl + C = detener", 0.03)
    linea()
    
    try:
        updater.start_polling()
        updater.idle()
    except KeyboardInterrupt:
        lento("\n  👋 Bot detenido", 0.03)
        time.sleep(0.5)

if __name__ == "__main__":
    ejecutar_bot_telegram()
