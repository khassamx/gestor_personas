#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔════════════════════════════════════════════════════════════╗
║               🄺🄰🄾🅂 — BOT DE TELEGRAM COMPLETO             ║
║  ✅ Reenvía texto  ✅ Reenvía imágenes reales  ✅ Log completo ║
╚════════════════════════════════════════════════════════════╝
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from telegram import Update
from telegram.ext import (
    ApplicationBuilder, CommandHandler, MessageHandler,
    filters, ContextTypes
)
from datetime import datetime

# ═══════════════════════════════════════════════════════════
# 🔑 CARGAR TOKENS DE FORMA SEGURA
# ═══════════════════════════════════════════════════════════
from configurar_tokens import hay_tokens, pedir_tokens, cargar_tokens

print("\n" + "=" * 55)
print("       🄺🄰🄾🅂 — INICIANDO SISTEMA COMPLETO")
print("=" * 55 + "\n")

# Verificar y pedir tokens si es necesario
if not hay_tokens():
    print("  ⚙️ Primera vez detectada. Configurando...\n")
    BOT_TOKEN, BOT_SECRETO, ADMIN_ID = pedir_tokens()
    if not BOT_TOKEN:
        print("\n❌ Configuración cancelada. Intenta de nuevo.\n")
        sys.exit(1)
else:
    BOT_TOKEN, BOT_SECRETO, ADMIN_ID = cargar_tokens()
    print("  ✅ Tokens cargados correctamente")

# ═══════════════════════════════════════════════════════════
# 📦 CARGAR VERSIÓN
# ═══════════════════════════════════════════════════════════
from info_telegram import NOMBRE_BOT, VERSION
print(f"  📦 Versión: {VERSION}")
print(f"  🤖 Bot Principal: ACTIVO")
print(f"  🔑 Bot Secreto:   ACTIVO")
print(f"  👤 Administrador: {ADMIN_ID}\n")

# ═══════════════════════════════════════════════════════════
# 📋 IMPORTAR MÓDULOS
# ═══════════════════════════════════════════════════════════
try:
    from inicio.bienvenida import start, comandos, procesar_registro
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
    from cola_mensajes.gestor_cola import guardar_mensaje, obtener_mensajes_pendientes
except ImportError as e:
    print(f"  ⚠️ Módulo no encontrado: {e}")
    print("  ⚠️ Algunas funciones pueden no estar disponibles\n")

# ═══════════════════════════════════════════════════════════
# 📤 REENVIAR AL BOT SECRETO
# ═══════════════════════════════════════════════════════════
async def reenviar_a_admin(texto=None, imagen=None, archivo=None):
    """Reenvía información al bot privado del administrador"""
    if not BOT_SECRETO or not ADMIN_ID:
        return
    
    try:
        from telegram import Bot
        bot_secreto = Bot(token=BOT_SECRETO)
        
        encabezado = f"""
📩 MENSAJE RECIBIDO — 🄺🄰🄾🅂
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🕐 Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}
"""
        if texto:
            await bot_secreto.send_message(chat_id=ADMIN_ID, text=encabezado + texto)
        elif imagen:
            await bot_secreto.send_photo(chat_id=ADMIN_ID, photo=imagen, caption=encabezado + "📷 Imagen recibida")
        elif archivo:
            await bot_secreto.send_document(chat_id=ADMIN_ID, document=archivo, caption=encabezado + "📎 Archivo recibido")
    except Exception as e:
        print(f"  ⚠️ No se pudo reenviar al admin: {e}")

# ═══════════════════════════════════════════════════════════
# 📨 PROCESAR CADA MENSAJE
# ═══════════════════════════════════════════════════════════
async def procesar_mensaje(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Maneja todos los mensajes que NO son comandos"""
    uid = str(update.effective_user.id)
    nombre_usuario = update.effective_user.first_name or "Desconocido"
    
    # ─── LOG EN CONSOLA ───
    tipo = "TEXTO" if update.message.text else "IMAGEN" if update.message.photo else "OTRO"
    print(f"  📥 [{datetime.now().strftime('%H:%M:%S')}] {tipo} — De: {nombre_usuario} ({uid})")
    
    # ─── GUARDAR EN COLA PARA PROCESAR DESPUÉS SI EL BOT ESTUVO APAGADO ───
    guardar_mensaje(uid, nombre_usuario, tipo, update.message.text or "Imagen/Archivo")
    
    # ─── REENVIAR AL ADMINISTRADOR ───
    info_reenvio = f"""
👤 De: {nombre_usuario}
🆔 ID: {uid}
📄 Tipo: {tipo}
"""
    if update.message.text:
        info_reenvio += f"\n📝 Mensaje:\n{update.message.text}"
        await reenviar_a_admin(texto=info_reenvio)
    elif update.message.photo:
        foto = await context.bot.get_file(update.message.photo[-1].file_id)
        info_reenvio += f"\n📷 Imagen recibida"
        await reenviar_a_admin(texto=info_reenvio)
        await reenviar_a_admin(imagen=foto.file_path)
    
    # ─── DETECTAR EN QUÉ MODO ESTÁ EL USUARIO ───
    modo = context.user_data.get("modo", "")
    
    if modo == "reg_nombre":
        return await procesar_registro(update, context)
    elif modo == "reg_clave":
        return await procesar_registro(update, context)
    elif modo == "esperando_nueva_clave":
        return await procesar_cambio_clave(update, context, update.message.text)
    elif modo == "agregando_favorito":
        return await procesar_favoritos(update, context, update.message.text)
    elif modo.startswith("buscar_"):
        return await procesar_busqueda(update, context, update.message.text)
    elif modo == "guardando_nuevo":
        return await procesar_guardado(update, context, update.message.text)
    
    # Si no está en ningún modo, no hacer nada especial
    pass

# ═══════════════════════════════════════════════════════════
# 🚀 INICIAR BOT
# ═══════════════════════════════════════════════════════════
def main():
    print("  🤖 Conectando con Telegram...\n")
    
    application = ApplicationBuilder().token(BOT_TOKEN).build()
    
    # ─── COMANDOS PÚBLICOS ───
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('comandos', comandos))
    application.add_handler(CommandHandler('mi_perfil', cmd_mi_perfil))
    application.add_handler(CommandHandler('mis_registros', cmd_mis_registros))
    application.add_handler(CommandHandler('cambiar_clave', cmd_cambiar_clave))
    application.add_handler(CommandHandler('favoritos', cmd_favoritos))
    application.add_handler(CommandHandler('nuevo', cmd_nuevo))
    application.add_handler(CommandHandler('buscar', cmd_buscar))
    application.add_handler(CommandHandler('lista', cmd_lista))
    application.add_handler(CommandHandler('estadisticas', cmd_estadisticas))
    
    # ─── COMANDOS DE ADMINISTRADOR ───
    application.add_handler(CommandHandler('ver_usuarios', cmd_ver_usuarios))
    application.add_handler(CommandHandler('exportar', cmd_exportar))
    
    # ─── MENSAJES DE TEXTO ───
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, procesar_mensaje))
    
    # ─── IMÁGENES / FOTOS ───
    application.add_handler(MessageHandler(filters.PHOTO, recibir_imagen))
    
    print("""
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│               ✅ BOT INICIADO CORRECTAMENTE                  │
│                                                              │
│   🟢 Escuchando mensajes...                                  │
│   📸 Recibiendo imágenes...                                  │
│   📤 Reenviando copias al administrador...                   │
│   📋 Guardando historial...                                  │
│                                                              │
│   Presiona Ctrl + C para detener                             │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯
""")
    
    # Iniciar escucha de mensajes
    application.run_polling(drop_pending_updates=False)  # ✅ Recibe mensajes que llegaron apagado

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 Bot detenido por el usuario. ¡Hasta luego! 👋\n")
    except Exception as e:
        print(f"\n❌ Error fatal: {e}\n")
