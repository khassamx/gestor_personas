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
from configurar_tokens import tokens_existen, pedir_tokens, cargar_tokens

print("\n" + "=" * 55)
print("       🄺🄰🄾🅂 — INICIANDO SISTEMA COMPLETO")
print("=" * 55 + "\n")

# Verificar y pedir tokens si es necesario
if not tokens_existen():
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
except ImportError as e:
    async def start(u, c): await u.message.reply_text("✅ Bot listo")
    async def comandos(u, c): await u.message.reply_text("/start /nuevo /buscar /lista /mi_perfil /cambiar_clave /favoritos /estadisticas")
    async def procesar_registro(u, c): return False
    print(f"  ⚠️ Módulo bienvenida no cargado: {e}")

try:
    from guardar.paso_a_paso import cmd_nuevo, procesar_guardado
except ImportError:
    async def cmd_nuevo(u, c): await u.message.reply_text("✏️ Envía los datos para guardar")
    procesar_guardado = None
    print("  ⚠️ Módulo guardar no cargado")

try:
    from buscar.buscar import cmd_buscar, procesar_busqueda
except ImportError:
    async def cmd_buscar(u, c): await u.message.reply_text("🔍 Escribe lo que quieres buscar")
    procesar_busqueda = None
    print("  ⚠️ Módulo buscar no cargado")

try:
    from buscar.lista import cmd_lista
except ImportError:
    async def cmd_lista(u, c): await u.message.reply_text("📋 Lista no disponible")
    print("  ⚠️ Módulo lista no cargado")

try:
    from imagen.leer_foto import recibir_imagen
except ImportError:
    async def recibir_imagen(u, c): await u.message.reply_text("📸 Imagen recibida — módulo OCR no disponible")
    print("  ⚠️ Módulo leer_foto no cargado")

try:
    from perfil.mi_perfil import cmd_mi_perfil, cmd_mis_registros
except ImportError:
    async def cmd_mi_perfil(u, c): await u.message.reply_text("👤 Perfil no disponible")
    async def cmd_mis_registros(u, c): await u.message.reply_text("📂 Registros no disponibles")
    print("  ⚠️ Módulo mi_perfil no cargado")

try:
    from perfil.cambiar_clave import cmd_cambiar_clave, procesar_cambio_clave
except ImportError:
    async def cmd_cambiar_clave(u, c): await u.message.reply_text("🔑 Escribe tu nueva contraseña")
    procesar_cambio_clave = None
    print("  ⚠️ Módulo cambiar_clave no cargado")

try:
    from perfil.favoritos import cmd_favoritos, procesar_favoritos
except ImportError:
    async def cmd_favoritos(u, c): await u.message.reply_text("⭐ Escribe el nombre para agregar a favoritos")
    procesar_favoritos = None
    print("  ⚠️ Módulo favoritos no cargado")

try:
    from admin.ver_usuarios import cmd_ver_usuarios
except ImportError:
    async def cmd_ver_usuarios(u, c): await u.message.reply_text("⚠️ Panel de usuarios no disponible")
    print("  ⚠️ Módulo ver_usuarios no cargado")

try:
    from admin.exportar import cmd_exportar
except ImportError:
    async def cmd_exportar(u, c): await u.message.reply_text("📤 Exportación no disponible")
    print("  ⚠️ Módulo exportar no cargado")

try:
    from reportes.estadisticas import cmd_estadisticas
except ImportError:
    async def cmd_estadisticas(u, c): await u.message.reply_text("📊 Estadísticas no disponibles")
    print("  ⚠️ Módulo estadisticas no cargado")

try:
    from cola_mensajes.gestor_cola import guardar_mensaje
except ImportError:
    def guardar_mensaje(uid, nombre, tipo, texto): pass
    print("  ⚠️ Módulo cola_mensajes no cargado")

# ═══════════════════════════════════════════════════════════
# 📤 REENVIAR AL BOT SECRETO
# ═══════════════════════════════════════════════════════════
async def reenviar_a_admin(texto=None, imagen=None):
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
    if update.message.text:
        tipo = "TEXTO"
        contenido = update.message.text[:50]
    elif update.message.photo:
        tipo = "IMAGEN"
        contenido = "[Foto]"
    else:
        tipo = "OTRO"
        contenido = "[Archivo/Mensaje]"
    
    print(f"  📥 [{datetime.now().strftime('%H:%M:%S')}] {tipo} — {nombre_usuario} ({uid}) → {contenido}")
    
    # ─── GUARDAR EN COLA ───
    guardar_mensaje(uid, nombre_usuario, tipo, contenido)
    
    # ─── REENVIAR AL ADMINISTRADOR ───
    info_reenvio = f"👤 De: {nombre_usuario}\n🆔 ID: {uid}\n📄 Tipo: {tipo}"
    if update.message.text:
        info_reenvio += f"\n📝 Mensaje:\n{update.message.text}"
        await reenviar_a_admin(texto=info_reenvio)
    elif update.message.photo:
        info_reenvio += "\n📷 Imagen recibida"
        await reenviar_a_admin(texto=info_reenvio)
        foto = await context.bot.get_file(update.message.photo[-1].file_id)
        await reenviar_a_admin(imagen=foto.file_id)
    
    # ─── DETECTAR MODO DEL USUARIO ───
    modo = context.user_data.get("modo", "")
    
    if modo == "reg_nombre" or modo == "reg_clave":
        return await procesar_registro(update, context) if callable(procesar_registro) else None
    elif modo == "esperando_nueva_clave" and procesar_cambio_clave:
        return await procesar_cambio_clave(update, context, update.message.text)
    elif modo == "agregando_favorito" and procesar_favoritos:
        return await procesar_favoritos(update, context, update.message.text)
    elif modo.startswith("buscar_") and procesar_busqueda:
        return await procesar_busqueda(update, context, update.message.text)
    elif modo == "guardando_nuevo" and procesar_guardado:
        return await procesar_guardado(update, context, update.message.text)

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
    
    # Iniciar escucha — NO descarta mensajes pendientes
    application.run_polling(drop_pending_updates=False)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 Bot detenido. ¡Hasta luego! 👋\n")
    except Exception as e:
        print(f"\n❌ Error: {e}\n")
        input("Presiona ENTER para salir...")
