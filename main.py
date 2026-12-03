#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🄺🄰🄾🅂 — Gestor de Personas
Main principal — Conecta todos los módulos
"""
import os
import sys
import time

# Importar funciones auxiliares
from funciones_aux import linea, lento, cargar_datos

# ─── CARGAR MÓDULOS ───
def cargar_modulos():
    print("\n  ⏳ Cargando módulos...")
    
    # Iniciar Telegram automáticamente en segundo plano
    try:
        from telegram.main_telegram import ejecutar_bot_telegram
        print("  ✅ Telegram: ACTIVO")
    except Exception as e:
        print(f"  ⚠️ Telegram: Error - {e}")
    
    time.sleep(0.5)
    print("  ✅ Sistema listo!\n")

# ─── MENÚ PRINCIPAL ───
def mostrar_menu():
    linea()
    print("       🄺🄰🄾🅂  —  VERSIÓN 2.0")
    linea()
    print("""
  1. 📝 Guardar nueva persona
  2. 📋 Ver todos los registros
  3. 🔍 Buscar persona
  4. ✏️ Modificar datos
  5. ❌ Eliminar registro
  6. ⭐ Favoritos
  7. 💾 Respaldar datos
  8. 📂 Restaurar datos
  9. 📤 Subir desde imagen (OCR)
 10. 🌐 Abrir interfaz Web
  11. 📧 Correo / Enviar datos
  0. ❌ Salir del sistema
    """)
    linea()
    return input("  ➤ Selecciona una opción: ").strip()

# ─── EJECUTAR OPCIONES ───
def ejecutar_opcion(opcion):
    if opcion == "1":
        from sistema.main_sistema import opcion_guardar
        opcion_guardar()
    elif opcion == "2":
        from sistema.main_sistema import opcion_ver_todas
        opcion_ver_todas()
    elif opcion == "3":
        from sistema.main_sistema import opcion_buscar
        opcion_buscar()
    elif opcion == "4":
        from sistema.main_sistema import opcion_modificar
        opcion_modificar()
    elif opcion == "5":
        from sistema.main_sistema import opcion_eliminar
        opcion_eliminar()
    elif opcion == "6":
        from sistema.main_sistema import opcion_favoritos
        opcion_favoritos()
    elif opcion == "7":
        from sistema.main_sistema import opcion_respaldar
        opcion_respaldar()
    elif opcion == "8":
        from sistema.main_sistema import opcion_restaurar
        opcion_restaurar()
    elif opcion == "9":
        from sistema.main_sistema import opcion_ocr
        opcion_ocr()
    elif opcion == "10":
        from web.main_web import iniciar_servidor
        print("\n  🌐 Abriendo servidor web...")
        iniciar_servidor()
    elif opcion == "11":
        from correo.main_correo import gestor_correo
        gestor_correo()
    elif opcion == "0":
        return False
    else:
        print("\n  ⚠️ Opción no válida. Intenta nuevamente.")
    input("\n  Presiona ENTER para continuar...")
    return True

# ─── PROGRAMA PRINCIPAL ───
def main():
    os.system('clear')
    linea()
    lento("       🄺🄰🄾🅂  —  GESTOR DE PERSONAS", 0.05)
    linea()
    cargar_modulos()
    
    while True:
        os.system('clear')
        opcion = mostrar_menu()
        continuar = ejecutar_opcion(opcion)
        if not continuar:
            linea()
            lento("  👋 Gracias por usar KAOS — ¡Hasta pronto!", 0.05)
            linea()
            break

if __name__ == "__main__":
    main()
