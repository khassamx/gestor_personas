#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🄺🄰🄾🅂 Bot — Principal
✅ Procesa mensajes pendientes al encender
✅ Reenvía TODO al bot secreto
✅ Datos privados por usuario
✅ Carga manual + desde imagen
✅ Panel de administrador completo
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from datetime import datetime

# ─── CONFIGURACIÓN ───
from info_telegram import BOT_TOKEN
print("  🤖 🄺🄰🄾🅂 Bot — Iniciando...")

# ─── IMPORTAR TODOS LOS MÓDULOS ───
from cola_mensajes.gestor_cola import procesar_todos_al_encender, guardar_en_cola
from reenvio_secreto.bot_reenvio import iniciar_bot_secreto, reenviar_a_creador
from usuarios.gestor import verificar_telegram, registrar, es_admin
from inicio.bienvenida import start, comandos, ayuda
from guardar.paso_a_paso import cmd_nuevo, procesar_guardado
from buscar.buscar import cmd_buscar, procesar_busqueda
from buscar.lista import cmd_lista
from imagen.leer_foto import recibir_imagen
from perfil.mi_perfil import cmd_mi_perfil, cmd_mis_registros
from perfil.cambiar_clave import cmd_cambiar_clave, procesar_cambio_clave
from perfil.favoritos import cmd_favoritos, procesar_favoritos
from admin.ver_usuarios import cmd_ver_usuarios
from admin.exportar import cmd_exportar
from reportes.estadisticas import cmd_estadisticas
from funciones_aux import cargar_datos, guardar_datos

# ═══════════════════════════════════════════════════════════════
# 🔄 FUNCIÓN AUXILIAR: Guardar y reenviar TODO al creador
# ═══════════════════════════════════════════════════════════════
async def guardar_y_reenviar(update: Update, tipo: str, contenido: str = ""):
    uid = str(update.effective_user.id)
    nombre = update.effective_user.first_name or "Usuario"
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    guardar_en_cola(tipo, uid, nombre, contenido, fecha)
    await reenviar_a_creador(tipo, uid, nombre, contenido, fecha)

# ═══════════════════════════════════════════════════════════════
# 📨 PROCESAR MENSAJES DE TEXTO
# ═══════════════════════════════════════════════════════════════
async def procesar_texto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text.strip()
    uid = str(update.effective_user.id)
    modo = context.user_data.get("modo", "")

    # Guardar y reenviar TODO al creador
    await guardar_y_reenviar(update, "texto", texto)

    # ── Registro de nuevos usuarios ──
    if modo == "reg_nombre":
        context.user_data["usuario_temp"] = texto
        context.user_data["modo"] = "reg_clave"
        await update.message.reply_text("✅ Nombre guardado.\n👉 Ahora crea una contraseña:")
        return
    if modo == "reg_clave":
        ok, msj = registrar(context.user_data["usuario_temp"], texto, uid)
        context.user_data.clear()
        await update.message.reply_text(f"{msj}\n✅ Ya podés usar el bot! Escribe /comandos")
        return

    # ── Modos de trabajo ──
    if modo.startswith("guardar"):
        await procesar_guardado(update, context, texto)
    elif modo == "buscando":
        await procesar_busqueda(update, context, texto)
    elif modo.startswith("cambiar_clave"):
        await procesar_cambio_clave(update, context, texto)
    elif modo == "favorito_confirmar":
        await procesar_favoritos(update, context, texto)

    # ── Confirmar datos desde imagen ──
    elif "datos_pendientes" in context.user_data:
        if texto.lower() in ["sí", "si", "s", "yes"]:
            datos = context.user_data["datos_pendientes"]
            ok, nombre_usuario = verificar_telegram(uid)
            datos["quien_cargo"] = nombre_usuario
            datos["fecha_carga"] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            personas = cargar_datos()
            personas.append(datos)
            guardar_datos(personas)
            await update.message.reply_text("✅ ¡Guardado con éxito!")
        else:
            await update.message.reply_text("❌ No se guardó")
        context.user_data.clear()

    # ── Mensaje por defecto ──
    else:
        await update.message.reply_text("Escribe /comandos para ver las opciones disponibles")

# ═══════════════════════════════════════════════════════════════
# 📸 PROCESAR IMÁGENES
# ═══════════════════════════════════════════════════════════════
async def procesar_imagen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    ok, nombre_usuario = verificar_telegram(uid)
    if not ok:
        await update.message.reply_text("⚠️ Usa /start primero")
        return

    # Guardar y reenviar aviso al creador
    await guardar_y_reenviar(update, "imagen", "📷 Imagen recibida")

    # Procesar con OCR
    await recibir_imagen(update, context)

# ═══════════════════════════════════════════════════════════════
# 📋 CONFIGURAR COMANDOS
# ═══════════════════════════════════════════════════════════════
def setup_comandos(app):
    # Comandos públicos
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('comandos', comandos))
    app.add_handler(CommandHandler('ayuda', ayuda))
    app.add_handler(CommandHandler('nuevo', cmd_nuevo))
    app.add_handler(CommandHandler('lista', cmd_lista))
    app.add_handler(CommandHandler('buscar', cmd_buscar))
    app.add_handler(CommandHandler('mi_perfil', cmd_mi_perfil))
    app.add_handler(CommandHandler('mis_registros', cmd_mis_registros))
    app.add_handler(CommandHandler('cambiar_clave', cmd_cambiar_clave))
    app.add_handler(CommandHandler('favorito', cmd_favoritos))

    # Comandos de administrador
    app.add_handler(CommandHandler('ver_usuarios', cmd_ver_usuarios))
    app.add_handler(CommandHandler('exportar', cmd_exportar))
    app.add_handler(CommandHandler('estadisticas', cmd_estadisticas))

    # Mensajes
    app.add_handler(MessageHandler(filters.PHOTO, procesar_imagen))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, procesar_texto))

# ═══════════════════════════════════════════════════════════════
# 🟢 INICIAR TODO
# ═══════════════════════════════════════════════════════════════
def ejecutar_bot_telegram():
    if not BOT_TOKEN or BOT_TOKEN == "PON_TU_TOKEN_AQUI":
        print("  ⚠️ Configura BOT_TOKEN en info_telegram.py primero")
        return

    # 1. Procesar mensajes pendientes al encender
    pendientes = procesar_todos_al_encender()
    if pendientes > 0:
        print(f"  ✅ {pendientes} mensajes pendientes procesados")

    # 2. Iniciar bot secreto en segundo plano
    iniciar_bot_secreto()

    # 3. Iniciar bot principal
    print("  ✅ Bot principal conectado y activo")
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    setup_comandos(app)
    app.run_polling()

# ─── ARRANQUE ───
if __name__ == "__main__":
    ejecutar_bot_telegram()
