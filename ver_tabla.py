#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from funciones_aux import lento, linea, limpiar_pantalla, cargar_datos

def ejecutar_ver_tabla():
    personas = cargar_datos()

    if not personas:
        linea()
        lento("  ⚠️ No hay personas guardadas aún.", 0.03)
        linea()
        time.sleep(1)
        return

    limpiar_pantalla()
    linea()
    lento("      📋 LISTADO EN TABLA — Total: {} personas".format(len(personas)), 0.05)
    linea()
    lento("  #  NOMBRE                     CÉDULA        CELULAR")
    lento("  ────────────────────────────────────────────────────────────────")
    
    for idx, p in enumerate(personas, 1):
        nombre = p.get('nombre_completo', 'Sin nombre')[:25]
        cedula = p.get('numero_cedula', '')[:12]
        celular = p.get('celular', '')[:12]
        estrella = " ⭐" if p.get('favorito') else ""
        lento(f"  {idx:<3}{nombre:<26}{cedula:<14}{celular}{estrella}")
    
    linea()
    lento("  ⓘ Las personas con ⭐ son favoritos")
    input("\nPresiona ENTER para volver al menú...")

if __name__ == "__main__":
    ejecutar_ver_tabla()
