#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🄺🄰🄾🅂 — SISTEMA PRINCIPAL
Menú completo con opción de actualización
"""
import os
import subprocess
import sys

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

def mostrar_menu():
    print("""
══════════════════════════════════════════════════════════════
  1. 🤖 Iniciar Bot de Telegram
  2. 📥 Mensajes pendientes
  3. 🔄 Actualizar desde GitHub
  0. 🚪 Salir del sistema
══════════════════════════════════════════════════════════════
""")
    return input("➤ Selecciona una opción: ").strip()

def iniciar_bot():
    print("\n🤖 Iniciando Bot de Telegram...")
    print("══════════════════════════════════════════════")
    
    ruta = os.path.join(os.path.dirname(__file__), "telegram", "main_telegram.py")
    
    if not os.path.exists(ruta):
        print(f"❌ No encontrado: {ruta}")
        print("⚠️ Verifica que exista telegram/main_telegram.py")
        input("\nPresiona ENTER...")
        return
    
    print("✅ Conectando... (Ctrl+C para volver)\n")
    try:
        subprocess.run([sys.executable, ruta])
    except KeyboardInterrupt:
        print("\n⏸️ Bot detenido")
    
    print("\n✅ Volviendo al menú...")
    input("ENTER para continuar...")

def ver_pendientes():
    print("\n📥 MENSAJES PENDIENTES")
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
                print(f"🕐 {m.get('fecha_recibido', '---')} | {m.get('nombre_usuario', 'Desconocido')}")
                print(f"   → {m.get('contenido', '')[:60]}")
                print()
    except Exception as e:
        print(f"⚠️ No disponible: {e}")
    input("\nPresiona ENTER...")

def actualizar_git():
    print("\n🔄 ACTUALIZAR DESDE GITHUB")
    print("══════════════════════════════════════════════")
    print("📡 Buscando actualizaciones...\n")
    
    try:
        # Guardar cambios locales temporalmente
        resultado = subprocess.run(["git", "stash"], capture_output=True, text=True)
        if "Saved" in resultado.stdout:
            print("✅ Cambios locales guardados temporalmente")
        
        # Traer actualizaciones
        resultado = subprocess.run(["git", "pull", "origin", "main"], capture_output=True, text=True)
        
        if resultado.returncode == 0:
            print("✅ Actualizado correctamente!")
            if "Already up to date" in resultado.stdout:
                print("📌 Ya tenés la última versión")
        else:
            print(f"❌ Error al actualizar:\n{resultado.stderr}")
    
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n✅ Listo")
    input("Presiona ENTER para volver...")

def main():
    while True:
        mostrar_intro()
        opcion = mostrar_menu()
        
        if opcion == "1":
            iniciar_bot()
        elif opcion == "2":
            ver_pendientes()
        elif opcion == "3":
            actualizar_git()
        elif opcion == "0":
            print("\n👋 ¡Hasta luego!")
            break
        else:
            print("\n❌ Opción no válida")
            input("ENTER para continuar...")

if __name__ == "__main__":
    main()
