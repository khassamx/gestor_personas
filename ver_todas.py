#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from funciones_aux import lento, linea, cargar_datos

def ejecutar_ver_todas():
    personas = cargar_datos()
    
    if not personas:
        linea()
        lento("  ⚠️ No hay personas guardadas aún.", 0.03)
        linea()
        input("\nPresiona ENTER para volver...")
        return
    
    linea()
    lento(f"       📋 LISTA COMPLETA — Total: {len(personas)} personas", 0.05)
    linea()
    
    for i, p in enumerate(personas, 1):
        nombre = p.get("nombre_completo", "Sin nombre")
        celular = p.get("celular", "Sin celular")
        lento(f"  [{i}] │ {nombre} | 📱 {celular}")
    
    linea()
    input("\nPresiona ENTER para volver al menú...")

if __name__ == "__main__":
    ejecutar_ver_todas()
