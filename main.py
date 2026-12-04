#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🄺🄰🄾🅂 — SISTEMA PRINCIPAL
Menú que conecta con el corazón del sistema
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
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
""")

# ─── MENÚ PRINCIPAL ───
def mostrar_menu():
    print("""
══════════════════════════════════════════════════════════════
  1. 🤖 INICIAR SISTEMA COMPLETO (Bot de Telegram)
  2. Leer mensajes pendientes
  0. Salir del sistema
══════════════════════════════════════════════════════════════
""")
    return input("➤ Selecciona una opción: ").strip()

# ─── OPCIÓN 1: INICIAR TODO EL SISTEMA ───
def iniciar_sistema_completo():
    print("\n🤖 🄺🄰🄾🅂 — Iniciando sistema completo...")
    print("══════════════════════════════════════════════")
    
    ruta_bot = os.path.join(os.path.dirname(__file__), "telegram", "main_telegram.py")
    
    if not os.path.exists(ruta_bot):
        print(f"❌ No encontrado: {ruta_bot}")
        print("⚠️ Verifica que la carpeta telegram/ y main_telegram.py existan")
        input("\nPresiona ENTER para volver...")
        return
    
    print("✅ Conectando con el corazón del sistema...")
    print("📝 Si es la primera vez, te pedirá tus tokens de Telegram")
    print("🔒 Tus datos se guardan de forma segura y privada")
    print("-" * 55)
    print()
    
    # Ejecutar el sistema completo
    try:
        subprocess.run([sys.executable, ruta_bot])
    except KeyboardInterrupt:
        print("\n\n⏸️ Sistema detenido por el usuario")
    
    print("\n" + "-" * 55)
    print("✅ Sistema finalizado. Volviendo al menú principal...")
    input("Presiona ENTER para continuar...")

# ─── OPCIÓN 2: VER MENSAJES PENDIENTES ───
def ver_pendientes():
    print("\n📋 MENSAJES PENDIENTES")
    print("══════════════════════════════════════════════")
    
    ruta_cola = os.path.join(os.path.dirname(__file__), "telegram")
    if not os.path.exists(ruta_cola):
        print("❌ Carpeta telegram/ no encontrada")
        input("ENTER...")
        return
    
    sys.path.insert(0, ruta_cola)
    try:
        from cola_mensajes.gestor_cola import obtener_pendientes
        pendientes = obtener_pendientes()
        if not pendientes:
            print("✅ No hay mensajes pendientes")
        else:
            print(f"📥 Hay {len(pendientes)} mensaje(s) pendiente(s):\n")
            for m in pendientes:
                print(f"🕐 {m['fecha_recibido']} | 👤 {m['nombre_usuario']} | 📄 {m['tipo'].upper()}")
                if m['tipo'] == 'texto':
                    print(f"   → {m['contenido'][:60]}{'...' if len(m['contenido'])>60 else ''}")
                print()
    except Exception as e:
        print(f"❌ {e}")
    
    input("\nPresiona ENTER para volver...")

# ─── FUNCIÓN PRINCIPAL ───
def main():
    while True:
        mostrar_intro()
        opcion = mostrar_menu()
        
        if opcion == "1":
            iniciar_sistema_completo()
        elif opcion == "2":
            ver_pendientes()
        elif opcion == "0":
            print("\n👋 ¡Hasta luego! Gracias por usar 🄺🄰🄾🅂")
            break
        else:
            print("\n❌ Opción no válida. Intenta nuevamente.")
            input("Presiona ENTER para continuar...")

# ─── ARRANQUE ───
if __name__ == "__main__":
    main()
