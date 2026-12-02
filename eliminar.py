#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from funciones_aux import lento, linea, cargar_datos, guardar_datos

def ejecutar_eliminar():
    personas = cargar_datos()
    
    if not personas:
        linea()
        lento("  ⚠️ No hay personas guardadas aún.", 0.03)
        linea()
        time.sleep(1.2)
        return
    
    linea()
    lento("       🗑️ ELIMINAR PERSONA", 0.05)
    linea()
    lento("Escribe nombre o cédula de la persona a eliminar: ")
    termino = input("➤ ").strip().lower()
    
    coincidencias = []
    for i, p in enumerate(personas, 1):
        nombre = p.get("nombre_completo", "").lower()
        cedula = p.get("numero_cedula", "").lower()
        if termino in nombre or termino in cedula:
            coincidencias.append((i, p))
    
    if not coincidencias:
        linea()
        lento("  ❌ No se encontraron coincidencias.", 0.03)
        linea()
        time.sleep(1.2)
        return
    
    linea()
    lento(f"  📋 Se encontraron {len(coincidencias)} coincidencia(s):", 0.03)
    for idx, (_, p) in enumerate(coincidencias, 1):
        lento(f"     [{idx}] → {p.get('nombre_completo', 'Sin nombre')} | C.I: {p.get('numero_cedula', '---')}")
    linea()
    
    while True:
        seleccion = input("➤ Número de persona a eliminar: ").strip()
        if seleccion.isdigit() and 1 <= int(seleccion) <= len(coincidencias):
            indice_lista, persona = coincidencias[int(seleccion) - 1]
            indice_real = indice_lista - 1
            break
        lento("  ⚠️ Número inválido. Intenta nuevamente.\n", 0.03)
    
    nombre_p = persona.get("nombre_completo", "Sin nombre")
    lento(f"  ⚠️ ¡ATENCIÓN! Vas a ELIMINAR a: {nombre_p}")
    lento("  Escribe SI para confirmar, o cualquier otra cosa para cancelar: ")
    confirmar = input("➤ ").strip().upper()
    
    if confirmar == "SI":
        personas.pop(indice_real)
        guardar_datos(personas)
        linea()
        lento("  ✅ PERSONA ELIMINADA CORRECTAMENTE ✓", 0.05)
    else:
        lento("  ℹ️ Operación cancelada.", 0.03)
    
    linea()
    input("Presiona ENTER para volver al menú...")

if __name__ == "__main__":
    ejecutar_eliminar()
