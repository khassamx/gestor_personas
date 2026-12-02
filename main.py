#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from funciones_aux import lento, linea, limpiar_pantalla
from guardar import ejecutar_guardar
from ver_todas import ejecutar_ver_todas
from buscar import ejecutar_buscar
from modificar import ejecutar_modificar

def mostrar_menu():
    limpiar_pantalla()
    linea()
    lento("      🄶🄴🅂🅃🄾🅁 🄳🄴 🄸🄽🄵🄾🅁🄼🄰🄲🄸🄾🄽", 0.05)
    linea()
    lento("  1 │ 📝 Guardar nueva persona")
    lento("  2 │ 📋 Ver TODAS las personas")
    lento("  3 │ 🔍 Buscar persona")
    lento("  4 │ ✏️ Modificar datos de persona")
    lento("  0 │ 🚪 Salir del sistema")
    linea()
    opcion = input("➤ Selecciona una opción: ").strip()
    return opcion

def main():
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
        elif opcion == "0":
            linea()
            lento("  👋 Saliendo del sistema... ¡Hasta luego!", 0.03)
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
