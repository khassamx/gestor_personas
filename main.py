#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🄺🄰🄾🅂 — CORAZÓN DEL SISTEMA
Desde acá se inician TODOS los módulos
"""
import os
import subprocess
import sys

# ─── PANTALLA DE INICIO ───
def mostrar_intro():
    os.system('clear')
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║          🄺🄰🄾🅂   —   GESTOR DE PERSONAS                    ║
║                    CORAZÓN DEL SISTEMA                       ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
""")

# ─── MENÚ COMPLETO ───
def mostrar_menu():
    print("""
══════════════════════════════════════════════════════════════
  1. 💾 Guardar datos de persona
  2. 📋 Ver todos los registros
  3. 🔍 Buscar persona
  4. ✏️ Modificar información
  5. ⭐ Mis favoritos
  6. 📸 Cargar desde imagen
  7. 🌐 Abrir sitio web
  8. 🤖 Iniciar Bot de Telegram
  9. 📥 Mensajes pendientes
  0. 🚪 Salir del sistema
══════════════════════════════════════════════════════════════
""")
    return input("➤ Selecciona una opción: ").strip()

# ─── FUNCIONES DEL SISTEMA LOCAL ───
def opcion_1_guardar():
    print("\n💾 Abriendo: Guardar persona...")
    try:
        from sistema.guardar import ejecutar_guardar
        ejecutar_guardar()
    except ImportError as e:
        print(f"⚠️ Módulo no disponible: {e}")
    input("\nENTER para volver...")

def opcion_2_ver_todos():
    print("\n📋 Abriendo: Ver todos...")
    try:
        from sistema.ver_todos import ejecutar_ver_todos
        ejecutar_ver_todos()
    except ImportError as e:
        print(f"⚠️ Módulo no disponible: {e}")
    input("\nENTER para volver...")

def opcion_3_buscar():
    print("\n🔍 Abriendo: Buscar persona...")
    try:
        from sistema.buscar import ejecutar_buscar
        ejecutar_buscar()
    except ImportError as e:
        print(f"⚠️ Módulo no disponible: {e}")
    input("\nENTER para volver...")

def opcion_4_modificar():
    print("\n✏️ Abriendo: Modificar información...")
    try:
        from sistema.modificar import ejecutar_modificar
        ejecutar_modificar()
    except ImportError as e:
        print(f"⚠️ Módulo no disponible: {e}")
    input("\nENTER para volver...")

def opcion_5_favoritos():
    print("\n⭐ Abriendo: Favoritos...")
    try:
        from sistema.favoritos import ejecutar_favoritos
        ejecutar_favoritos()
    except ImportError as e:
        print(f"⚠️ Módulo no disponible: {e}")
    input("\nENTER para volver...")

def opcion_6_desde_imagen():
    print("\n📸 Abriendo: Cargar desde imagen...")
    try:
        import subir_web
        subir_web.ejecutar_web_subida()
    except ImportError as e:
        print(f"⚠️ Módulo no disponible: {e}")
    input("\nENTER para volver...")

def opcion_7_web():
    print("\n🌐 Abriendo: Sitio web...")
    print("➡️ Abre en navegador: http://127.0.0.1:5000")
    try:
        import subir_web
        subir_web.ejecutar_web_subida()
    except ImportError as e:
        print(f"⚠️ Módulo no disponible: {e}")
    input("\nENTER para volver...")

# ─── FUNCIÓN CLAVE: INICIAR BOT DE TELEGRAM ───
def opcion_8_bot_telegram():
    print("\n🤖 INICIANDO BOT DE TELEGRAM DESDE EL CORAZÓN...")
    print("══════════════════════════════════════════════")
    
    # Ruta directa al archivo
    ruta_bot = os.path.join(os.path.dirname(__file__), "telegram", "main_telegram.py")
    
    if not os.path.exists(ruta_bot):
        print(f"❌ ARCHIVO NO ENCONTRADO")
        print(f"📁 Buscando en: {ruta_bot}")
        print("⚠️ Asegúrate de que exista: telegram/main_telegram.py")
        input("\nENTER para volver...")
        return
    
    print(f"✅ Conectado a: telegram/main_telegram.py")
    print("🔄 Iniciando... (Ctrl+C para volver)")
    print("-" * 50 + "\n")
    
    # Ejecutar el bot — NO se va a separar, arranca desde acá
    subprocess.run([sys.executable, ruta_bot])
    
    print("\n" + "-" * 50)
    print("✅ Bot finalizado. Volviendo al corazón del sistema...")
    input("ENTER para continuar...")

def opcion_9_mensajes_pendientes():
    print("\n📥 Mensajes pendientes de Telegram:")
    print("══════════════════════════════════════════════")
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), "telegram"))
        from cola_mensajes.gestor_cola import obtener_pendientes
        pendientes = obtener_pendientes()
        if not pendientes:
            print("✅ No hay mensajes pendientes")
        else:
            print(f"📥 {len(pendientes)} mensajes pendientes:\n")
            for m in pendientes:
                print(f"🕐 {m['fecha_recibido']} | {m['nombre_usuario']}")
    except Exception as e:
        print(f"⚠️ No disponible: {e}")
    input("\nENTER para volver...")

# ─── PROGRAMA PRINCIPAL ───
def main():
    while True:
        mostrar_intro()
        opcion = mostrar_menu()
        
        if opcion == "1": opcion_1_guardar()
        elif opcion == "2": opcion_2_ver_todos()
        elif opcion == "3": opcion_3_buscar()
        elif opcion == "4": opcion_4_modificar()
        elif opcion == "5": opcion_5_favoritos()
        elif opcion == "6": opcion_6_desde_imagen()
        elif opcion == "7": opcion_7_web()
        elif opcion == "8": opcion_8_bot_telegram()
        elif opcion == "9": opcion_9_mensajes_pendientes()
        elif opcion == "0":
            print("\n👋 ¡Hasta luego! Corazón del sistema detenido")
            break
        else:
            print("\n❌ Opción no válida")
            input("ENTER para continuar...")

# ─── PUNTO DE ARRANQUE ÚNICO ───
if __name__ == "__main__":
    main()
