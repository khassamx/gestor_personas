#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import subprocess
import sys

def mostrar_intro():
    os.system('clear')
    print("""
╔════════════════════════════════════════╗
║        🄺🄰🄾🅂 — SISTEMA PRINCIPAL       ║
╚════════════════════════════════════════╝
""")

def mostrar_menu():
    print("""
══════════════════════════════════════════
  1. 🤖 Iniciar Bot de Telegram
  0. Salir
══════════════════════════════════════════
""")
    return input("➤ Elige una opción: ").strip()

def abrir_bot():
    print("\n🤖 Conectando con el Bot de Telegram...")
    print("══════════════════════════════════════════")
    
    ruta = os.path.join(os.path.dirname(__file__), "telegram", "main_telegram.py")
    
    if not os.path.exists(ruta):
        print(f"❌ No encontrado:\n   {ruta}")
        print("⚠️ Verifica que main_telegram.py esté dentro de la carpeta telegram/")
        input("\nPresiona ENTER...")
        return
    
    print("✅ Archivo encontrado. Iniciando...\n")
    subprocess.run([sys.executable, ruta])
    print("\n✅ Bot detenido. Volviendo al menú...")
    input("Presiona ENTER...")

def main():
    while True:
        mostrar_intro()
        opcion = mostrar_menu()
        
        if opcion == "1":
            abrir_bot()
        elif opcion == "0":
            print("\n👋 ¡Hasta luego!")
            break
        else:
            print("\n❌ Opción inválida")
            input("Presiona ENTER...")

if __name__ == "__main__":
    main()
