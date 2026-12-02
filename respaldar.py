#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
import os
from datetime import datetime
from funciones_aux import lento, linea, ARCHIVO_DATOS

def ejecutar_respaldar():
    linea()
    lento("       💾 RESPALDO DE DATOS", 0.05)
    linea()
    
    if not os.path.exists(ARCHIVO_DATOS):
        lento("  ⚠️ No hay datos para respaldar aún.", 0.03)
        linea()
        time.sleep(1.2)
        return
    
    fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
    nombre_respaldo = f"respaldo_personas_{fecha}.txt"
    
    with open(ARCHIVO_DATOS, "r", encoding="utf-8") as origen:
        contenido = origen.read()
    
    with open(nombre_respaldo, "w", encoding="utf-8") as destino:
        destino.write(contenido)
    
    linea()
    lento(f"  ✅ RESPALDO CREADO: {nombre_respaldo}", 0.05)
    lento(f"  📂 Ubicación: carpeta actual del proyecto", 0.03)
    linea()
    input("Presiona ENTER para volver al menú...")

if __name__ == "__main__":
    ejecutar_respaldar()
