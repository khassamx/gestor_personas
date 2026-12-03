#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🄺🄰🄾🅂 — Gestor de Personas
Menú principal del sistema
"""
import sys
import os

# ─── PANTALLA DE INICIO ───
def mostrar_intro():
    os.system('clear')
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║          🄺🄰🄾🅂   —   GESTOR DE PERSONAS                    ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
""")

# ─── MENÚ PRINCIPAL ───
def mostrar_menu():
    print("""
══════════════════════════════════════════════════════════════
  1. Guardar datos de persona
  2. Ver todos los registros
  3. Buscar persona
  4. Modificar información
  5. Mis favoritos
  6. Cargar datos desde imagen
  7. Abrir sitio web
  8. 🤖 Iniciar Bot de Telegram
  9. Leer mensajes pendientes
  0. Salir del sistema
══════════════════════════════════════════════════════════════
""")
    return input("➤ Selecciona una opción: ").strip()

# ─── OPCIONES DEL MENÚ ───
def opcion_1_guardar():
    try:
        from sistema.guardar import ejecutar_guardar
        ejecutar_guardar()
    except ImportError as e:
        print(f"⚠️ Módulo no disponible: {e}")

def opcion_2_ver_todos():
    try:
        from sistema.ver_todos import ejecutar_ver_todos
        ejecutar_ver_todos()
    except ImportError as e:
        print(f"⚠️ Módulo no disponible: {e}")

def opcion_3_buscar():
    try:
        from sistema.buscar import ejecutar_buscar
        ejecutar_buscar()
    except ImportError as e:
        print(f"⚠️ Módulo no disponible: {e}")

def opcion_4_modificar():
    try:
        from sistema.modificar import ejecutar_modificar
        ejecutar_modificar()
    except ImportError as e:
        print(f"⚠️ Módulo no disponible: {e}")

def opcion_5_favoritos():
    try:
        from sistema.favoritos import ejecutar_favoritos
        ejecutar_favoritos()
    except ImportError as e:
        print(f"⚠️ Módulo no disponible: {e}")

def opcion_6_desde_imagen():
    print("\n📤 Abriendo cargador de imágenes...")
    try:
        import subir_web
        subir_web.ejecutar_web_subida()
    except ImportError as e:
        print(f"⚠️ Módulo no disponible: {e}")

def opcion_7_web():
    print("\n🌐 Abriendo sitio web...")
    try:
        import subir_web
        print("➡️ Abre en tu navegador: http://127.0.0.1:5000")
        subir_web.ejecutar_web_subida()
    except ImportError as e:
        print(f"⚠️ No se pudo iniciar el servidor web: {e}")

def opcion_8_bot_telegram():
    print("\n🤖 Iniciando Bot de KAOS en Telegram...")
    print("══════════════════════════════════════════")
    try:
        ruta_main = os.path.join(os.path.dirname(__file__), "telegram", "main_telegram.py")
        if not os.path.exists(ruta_main):
            print(f"❌ No encontrado en: {ruta_main}")
            print("⚠️ Verifica que main_telegram.py esté dentro de la carpeta telegram/")
            return
        
        import importlib.util
        spec = importlib.util.spec_from_file_location("main_telegram", ruta_main)
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
        modulo.ejecutar_bot_telegram()
    except Exception as e:
        print(f"❌ Error al iniciar el bot: {e}")

def opcion_9_cola_mensajes():
    print("\n📋 Mensajes pendientes de Telegram:")
    print("══════════════════════════════════════════")
    try:
        ruta_cola = os.path.join(os.path.dirname(__file__), "telegram")
        sys.path.insert(0, ruta_cola)
        from cola_mensajes.gestor_cola import obtener_pendientes
        pendientes = obtener_pendientes()
        if not pendientes:
            print("✅ No hay mensajes pendientes")
        else:
            print(f"📥 Hay {len(pendientes)} mensaje(s) pendiente(s):\n")
            for m in pendientes:
                print(f"🕐 {m['fecha_recibido']} | 👤 {m['nombre_usuario']} | 📄 {m['tipo'].upper()}")
                if m['tipo'] == 'texto':
                    print(f"   → {m['contenido'][:50]}{'...' if len(m['contenido'])>50 else ''}")
                print()
    except Exception as e:
        print(f"❌ {e}")

# ─── FUNCIÓN PRINCIPAL ───
def main():
    mostrar_intro()
    
    while True:
        opcion = mostrar_menu()
        
        if opcion == "1":
            opcion_1_guardar()
        elif opcion == "2":
            opcion_2_ver_todos()
        elif opcion == "3":
            opcion_3_buscar()
        elif opcion == "4":
            opcion_4_modificar()
        elif opcion == "5":
            opcion_5_favoritos()
        elif opcion == "6":
            opcion_6_desde_imagen()
        elif opcion == "7":
            opcion_7_web()
        elif opcion == "8":
            opcion_8_bot_telegram()
        elif opcion == "9":
            opcion_9_cola_mensajes()
        elif opcion == "0":
            print("\n👋 ¡Hasta luego! Gracias por usar 🄺🄰🄾🅂")
            break
        else:
            print("\n❌ Opción no válida. Intenta nuevamente.")
        
        input("\nPresiona ENTER para volver al menú...")

# ─── ARRANQUE ───
if __name__ == "__main__":
    main()
