#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from funciones_aux import lento, linea, limpiar_pantalla, cargar_datos
from inicio import pantalla_inicio, pedir_contraseña
from guardar import ejecutar_guardar
from ver_tabla import ejecutar_ver_tabla
from ver_favoritos import ejecutar_ver_favoritos
from favoritos import ejecutar_favoritos
from buscar import ejecutar_buscar
from modificar import ejecutar_modificar
from eliminar import ejecutar_eliminar
from respaldar import ejecutar_respaldar
from restaurar import ejecutar_restaurar
from buscar_avanzado import ejecutar_buscar_avanzado
from subir_web import ejecutar_web_subida
from web_interfaz import ejecutar_web_interfaz
from bot_telegram import ejecutar_bot_telegram

def mostrar_menu():
    limpiar_pantalla()
    linea()
    print("      🄺🄰🄾🅂 — GESTOR DE INFORMACIÓN PERSONAL")
    print("           Versión 1.0 — Telegram Bot incluido")
    linea()
    
    personas = cargar_datos()
    print(f"  📊 Total registros: {len(personas)}")
    linea()
    
    print("  📁  —  DATOS —")
    print("  1 │ 📝 Guardar nueva persona")
    print("  2 │ 📋 Ver listado en tabla")
    print("  3 │ ⭐ Mis favoritos")
    print("  4 │ ✏️ Gestionar favoritos")
    print("  5 │ 🔍 Buscar persona")
    print("  6 │ 🔎 Búsqueda avanzada")
    print("  7 │ ✏️ Modificar datos")
    print("  8 │ 🗑️ Eliminar persona")
    linea()
    print("  🌐  —  HERRAMIENTAS WEB —")
    print("  9 │ 📷 Cargar imagen desde página web")
    print(" 10 │ 🌐 Ver datos en interfaz web")
    print(" 11 │ 🤖 Iniciar Bot de Telegram")
    linea()
    print("  💾  —  RESPALDOS —")
    print(" 12 │ 💾 Crear respaldo")
    print(" 13 │ 📥 Restaurar respaldo")
    linea()
    print("  0 │ 🚪 Salir del sistema")
    linea()

def main():
    if not pedir_contraseña():
        return
    
    while True:
        mostrar_menu()
        opcion = input("  ➤ Seleccioná una opción: ").strip()
        
        if opcion == "1":
            limpiar_pantalla()
            ejecutar_guardar()
        elif opcion == "2":
            limpiar_pantalla()
            ejecutar_ver_tabla()
        elif opcion == "3":
            limpiar_pantalla()
            ejecutar_ver_favoritos()
        elif opcion == "4":
            limpiar_pantalla()
            ejecutar_favoritos()
        elif opcion == "5":
            limpiar_pantalla()
            ejecutar_buscar()
        elif opcion == "6":
            limpiar_pantalla()
            ejecutar_buscar_avanzado()
        elif opcion == "7":
            limpiar_pantalla()
            ejecutar_modificar()
        elif opcion == "8":
            limpiar_pantalla()
            ejecutar_eliminar()
        elif opcion == "9":
            limpiar_pantalla()
            ejecutar_web_subida()
        elif opcion == "10":
            limpiar_pantalla()
            ejecutar_web_interfaz()
        elif opcion == "11":
            limpiar_pantalla()
            ejecutar_bot_telegram()
        elif opcion == "12":
            limpiar_pantalla()
            ejecutar_respaldar()
        elif opcion == "13":
            limpiar_pantalla()
            ejecutar_restaurar()
        elif opcion == "0":
            print("\n  👋 ¡Hasta luego! Gracias por usar KAOS")
            time.sleep(1)
            break
        else:
            linea()
            print("  ⚠️ Opción inválida. Intentá nuevamente.")
            linea()
            time.sleep(1)

if __name__ == "__main__":
    main()
