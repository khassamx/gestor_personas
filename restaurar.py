#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
import os
from funciones_aux import lento, linea, ARCHIVO_DATOS

def ejecutar_restaurar():
    linea()
    lento("       📥 RESTAURAR RESPALDO", 0.05)
    linea()
    
    archivos = [f for f in os.listdir(".") if f.startswith("respaldo_personas_") and f.endswith(".txt")]
    
    if not archivos:
        lento("  ⚠️ No se encontraron archivos de respaldo.", 0.03)
        linea()
        time.sleep(1.2)
        return
    
    lento("  📋 Respaldos disponibles:")
    for i, archivo in enumerate(archivos, 1):
        lento(f"     [{i}] → {archivo}")
    linea()
    
    while True:
        seleccion = input("➤ Número del respaldo a restaurar: ").strip()
        if seleccion.isdigit() and 1 <= int(seleccion) <= len(archivos):
            archivo_seleccionado = archivos[int(seleccion) - 1]
            break
        lento("  ⚠️ Número inválido. Intenta nuevamente.\n", 0.03)
    
    lento("  ⚠️ ¡ATENCIÓN! Esto reemplazará todos los datos actuales.")
    lento("  Escribe SI para confirmar: ")
    confirmar = input("➤ ").strip().upper()
    
    if confirmar == "SI":
        with open(archivo_seleccionado, "r", encoding="utf-8") as origen:
            contenido = origen.read()
        with open(ARCHIVO_DATOS, "w", encoding="utf-8") as destino:
            destino.write(contenido)
        linea()
        lento("  ✅ DATOS RESTAURADOS CORRECTAMENTE ✓", 0.05)
    else:
        lento("  ℹ️ Operación cancelada.", 0.03)
    
    linea()
    input("Presiona ENTER para volver al menú...")

if __name__ == "__main__":
    ejecutar_restaurar()
