#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import subprocess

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
  1. Sistema Principal
  2. 🤖 Iniciar Bot de Telegram
  0. Salir
══════════════════════════════════════════
""")
    return input("➤ Elige una opción: ").strip()

def abrir_bot():
    print("\n🤖 Conectando con Bot de Telegram...")
    ruta = os.path.join(os.path.dirname(__file__), "telegram", "main_telegram.py")
    
    if not os.path.exists(ruta):
        print(f"❌ No encontrado: {ruta}")
        print("⚠️ Creá el archivo main_telegram.py dentro de telegram/")
        return
    
    print("✅ Conectado! Presiona Ctrl+C para volver.\n")
    subprocess.run(["python3", ruta])
    print("\n✅ Volviendo al menú...")
    input("ENTER para continuar...")

def main():
    while True:
        mostrar_intro()
        opcion = mostrar_menu()
        
        if opcion == "1":
            print("\n📂 Sistema principal...")
            input("ENTER...")
        elif opcion == "2":
            abrir_bot()
        elif opcion == "0":
            print("\n👋 ¡Hasta luego!")
            break

if __name__ == "__main__":
    main()
