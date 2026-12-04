#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🄺🄰🄾🅂 — BOT DE TELEGRAM COMPLETO
✅ Configuración de tokens al iniciar
✅ Registro de usuarios con nombre y contraseña
✅ Guardado automático de todos los mensajes en cola
✅ Log completo en consola
✅ Reenvío a tu bot secreto
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from datetime import datetime

# ═══════════════════════════════════════════════════════════════
# 🔑 CARGAR O PEDIR TOKENS AL INICIAR
# ═══════════════════════════════════════════════════════════════
from configurar_tokens import hay_tokens, pedir_tokens, cargar_tokens

print("\n" + "=" * 55)
print("       🄺🄰🄾🅂 — INICIANDO SISTEMA COMPLETO")
print("=" * 55)

if not hay_tokens():
    print("\n⚠️ Primera vez detectada. Configuración necesaria:\n")
    BOT_TOKEN, BOT_TOKEN_REENVIO, TU_ID_TELEGRAM = pedir_tokens()
    if not BOT_TOKEN:
        print("\n❌ Configuración cancelada. Saliendo...")
        sys.exit(1)
else:
    BOT_TOKEN, BOT_TOKEN_REENVIO, TU_ID_TELEGRAM = cargar_tokens()
    print("  ✅ Configuración cargada correctamente")

print("  🤖 Bot Principal:    CONECTADO")
print("  🔑 Bot Secreto:       ACTIVO")
print(f"  👤 Administrador:     {TU_ID_TELEGRAM}")
print("=" * 55 + "\n")

# ═══════════════════════════════════════════════════════════════
# 📦 IMPORTAR TODOS LOS MÓDULOS
# ═══════════════════════════════════════════════════════════════
from usuarios.gestor import verificar_telegram, registrar
from inicio.bienvenida import start, comandos, ayuda
from cola_mensajes.gestor_cola import procesar_todos_al_encender, guardar_en_cola
from reenvio_secreto.bot_reenvio import iniciar_bot_secreto, reenviar_a_creador

# ═══════════════════════════════════════════════════════════════
# 🔄 FUNCIÓN PRINCIPAL: GUARDAR + LOG + REENVIAR TODO
# ═══════════════════════════════════════════════════════════════
async def guardar_y_reenviar(update: Update, tipo: str, contenido: str = ""):
    """
    Cada mensaje que llega al bot pasa por acá:
    ✅ Se guarda en la cola JSON
    ✅ Se muestra en el log de consola con formato claro
    ✅ Se reenvía a tu bot secreto en tiempo real
    """
    uid = str(update.effective_user.id)
    nombre_usuario = update.effective_user.first_name or "Usuario"
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    
    # 1️⃣ Guardar en cola de mensajes
    guardar_en_cola(tipo, uid, nombre_usuario, contenido, fecha)
    
    # 2️⃣ Mostrar en consola Y reenviar a tu bot secreto
    await reenviar_a_creador(tipo, uid, nombre_usuario, contenido, fecha)

# ═══════════════════════════════════════════════════════════════
# 📨 PROCESAR MENSAJES DE TEXTO
# ═══════════════════════════════════════════════════════════════
async def procesar_texto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text.strip()
    uid = str(update.effective_user.id)
    modo = context.user_data.get("modo", "")

    # ✅ PRIMERO: Guardar en cola, mostrar en log y reenviar
    await guardar_y_reenviar(update, "texto", texto)

    # ── PASO 1: Pedir nombre al nuevo usuario ──
    if modo == "reg_nombre":
        context.user_data["nombre_temp"] = texto
        context.user_data["modo"] = "reg_clave"
        await update.message.reply_text(f"✅ ¡Hola {texto}!\n🔑 Ahora crea una contraseña para tu cuenta:")
        return

    # ── PASO 2: Guardar contraseña y completar registro ──
    if modo == "reg_clave":
        nombre = context.user_data.get("nombre_temp", "Usuario")
        ok, msj = registrar(nombre, texto, uid)
        context.user_data.clear()
        await update.message.reply_text(f"{msj}\n✅ Ya podés usar el bot! Escribe /comandos")
        return

    # ── Verificar si está registrado ──
    ok, nombre_usuario = verificar_telegram(uid)
    if not ok:
        await update.message.reply_text("⚠️ Usa /start primero para registrarte")
        return

    # ── Mensaje por defecto ──
    await update.message.reply_text("Escribe /comandos para ver las opciones disponibles")

# ═══════════════════════════════════════════════════════════════
# 📸 PROCESAR IMÁGENES
# ═══════════════════════════════════════════════════════════════
async def procesar_imagen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    ok, nombre_usuario = verificar_telegram(uid)
    
    # ✅ Guardar y reenviar la imagen recibida
    await guardar_y_reenviar(update, "imagen", "📷 Imagen recibida")
    
    if not ok:
        await update.message.reply_text("⚠️ Usa /start primero para registrarte")
        return
    
    await update.message.reply_text("📸 Imagen recibida ✅")

# ═══════════════════════════════════════════════════════════════
# 📋 REGISTRAR TODOS LOS COMANDOS
# ═══════════════════════════════════════════════════════════════
def setup_comandos(app):
    # Comandos públicos
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('comandos', comandos))
    app.add_handler(CommandHandler('ayuda', ayuda))
    
    # Mensajes y fotos
    app.add_handler(MessageHandler(filters.PHOTO, procesar_imagen))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, procesar_texto))

# ═══════════════════════════════════════════════════════════════
# 🟢 INICIAR TODO EL SISTEMA
# ═══════════════════════════════════════════════════════════════
def ejecutar_bot_telegram():
    # 1️⃣ Procesar mensajes pendientes guardados cuando el bot estaba apagado
    pendientes = procesar_todos_al_encender()
    if pendientes > 0:
        print(f"  📥 Procesados {pendientes} mensajes pendientes\n")

    # 2️⃣ Iniciar sistema de reenvío
    iniciar_bot_secreto()

    # 3️⃣ Conectar y arrancar el bot principal
    print("  🔌 Conectando al servidor de Telegram...\n")
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    setup_comandos(app)
    app.run_polling()

# ─── PUNTO DE ARRANQUE ───
if __name__ == "__main__":
    ejecutar_bot_telegram()
