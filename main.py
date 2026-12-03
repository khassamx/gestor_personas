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

# ─── IMPORTAR FUNCIONES ───
def cargar_sistema():
    from funciones_aux import cargar_datos, guardar_datos
    return cargar_datos, guardar_datos

# ─── OPCIONES DEL MENÚ ───
def opcion_1_guardar():
    from sistema.guardar import ejecutar_guardar
    ejecutar_guardar()

def opcion_2_ver_todos():
    from sistema.ver_todos import ejecutar_ver_todos
    ejecutar_ver_todos()

def opcion_3_buscar():
    from sistema.buscar import ejecutar_buscar
    ejecutar_buscar()

def opcion_4_modificar():
    from sistema.modificar import ejecutar_modificar
    ejecutar_modificar()

def opcion_5_favoritos():
    from sistema.favoritos import ejecutar_favoritos
    ejecutar_favoritos()

def opcion_6_desde_imagen():
    print("\n📤 Abriendo cargador de imágenes...")
    try:
        from subir_web import ejecutar_web_subida
        ejecutar_web_subida()
    except ImportError:
        print("⚠️ Módulo no disponible")

def opcion_7_web():
    print("\n🌐 Abriendo sitio web...")
    try:
        from subir_web import ejecutar_web_subida
        print("➡️ Abre en tu navegador: http://127.0.0.1:5000")
        ejecutar_web_subida()
    except ImportError:
        print("⚠️ No se pudo iniciar el servidor web")

def opcion_8_bot_telegram():
    print("\n🤖 Iniciando Bot de KAOS en Telegram...")
    print("══════════════════════════════════════════")
    try:
        os.chdir(os.path.join(os.path.dirname(__file__), "telegram"))
        from main_telegram import ejecutar_bot_telegram
        ejecutar_bot_telegram()
    except ImportError as e:
        print(f"❌ Error al iniciar el bot: {e}")
        print("⚠️ Verifica que el archivo main_telegram.py esté en la carpeta telegram/")
    except Exception as e:
        print(f"❌ {e}")

def opcion_9_cola_mensajes():
    print("\n📋 Mensajes pendientes de Telegram:")
    print("══════════════════════════════════════════")
    try:
        os.chdir(os.path.join(os.path.dirname(__file__), "telegram"))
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
