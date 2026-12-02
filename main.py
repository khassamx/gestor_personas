#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from funciones_aux import lento, linea, limpiar_pantalla, cargar_datos
from inicio import pantalla_inicio, pedir_contraseña
from guardar import ejecutar_guardar
from ver_todas import ejecutar_ver_todas
from buscar import ejecutar_buscar
from modificar import ejecutar_modificar
from eliminar import ejecutar_eliminar
from respaldar import ejecutar_respaldar
from restaurar import ejecutar_restaurar
from buscar_avanzado import ejecutar_buscar_avanzado

def mostrar_menu():
    limpiar_pantalla()
    linea()
    lento("      🄶🄴🅂🅃🄾🅁 🄳🄴 🄸🄽🄵🄾🅁🄼🄰🄲🄸🄾🄽", 0.05)
    lento("           🄺🄰🄾🅂 — Versión 1.0", 0.05)
    linea()
    
    personas = cargar_datos()
    lento(f"  📊 Total de personas registradas: {len(personas)}")
    linea()
    
    lento("  1 │ 📝 Guardar nueva persona")
    lento("  2 │ 📋 Ver listado completo")
    lento("  3 │ 🔍 Búsqueda rápida")
    lento("  4 │ ✏️ Modificar datos")
    lento("  5 │ 🗑️ Eliminar persona")
    lento("  6 │ 💾 Crear respaldo")
    lento("  7 │ 📥 Restaurar respaldo")
    lento("  8 │ 🔎 Búsqueda avanzada")
    lento("  9 │ 📷 Cargar imagen desde página web")
    lento(" 10 │ 🌐 Ver todos los datos en interfaz web")
    lento("  0 │ 🚪 Salir del sistema")
    linea()
    opcion = input("➤ Selecciona una opción: ").strip()
    return opcion

def main():
    if not pedir_contraseña():
        return
    
    while True:
        opcion = mostrar_menu()
        
        if opcion == "1":
            limpiar_pantalla()
            ejecutar_guardar()
        elif opcion == "2":
            limpiar_pantalla()
            ejecutar_ver_todas()
        elif opcion == "3":
            limpiar_pantalla()
            ejecutar_buscar()
        elif opcion == "4":
            limpiar_pantalla()
            ejecutar_modificar()
        elif opcion == "5":
            limpiar_pantalla()
            ejecutar_eliminar()
        elif opcion == "6":
            limpiar_pantalla()
            ejecutar_respaldar()
        elif opcion == "7":
            limpiar_pantalla()
            ejecutar_restaurar()
        elif opcion == "8":
            limpiar_pantalla()
            ejecutar_buscar_avanzado()
        elif opcion == "9":
            limpiar_pantalla()
            from subir_web import ejecutar_web_subida
            ejecutar_web_subida()
        elif opcion == "10":
            limpiar_pantalla()
            from web_interfaz import ejecutar_web
            ejecutar_web()
        elif opcion == "0":
            linea()
            lento("  👋 Saliendo del sistema KAOS... ¡Hasta luego!", 0.03)
            linea()
            time.sleep(0.8)
            break
        else:
            linea()
            lento("  ⚠️ Opción no válida. Intenta nuevamente.", 0.03)
            linea()
            time.sleep(1.2)

if __name__ == "__main__":
    main()
