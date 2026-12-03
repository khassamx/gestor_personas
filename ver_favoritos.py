#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from funciones_aux import lento, linea, limpiar_pantalla, cargar_datos

def ejecutar_ver_favoritos():
    personas = cargar_datos()
    favoritos = [p for p in personas if p.get('favorito')]

    limpiar_pantalla()
    linea()
    lento("      ⭐ MIS FAVORITOS — Total: {}".format(len(favoritos)), 0.05)
    linea()

    if not favoritos:
        lento("  ⚠️ No tenés favoritos todavía.")
        lento("  Usá la opción 'Gestionar Favoritos' para marcarlos.")
    else:
        lento("  #  NOMBRE                     CÉDULA        CELULAR")
        lento("  ────────────────────────────────────────────────────────────────")
        for idx, p in enumerate(favoritos, 1):
            nombre = p.get('nombre_completo', 'Sin nombre')[:25]
            cedula = p.get('numero_cedula', '')[:12]
            celular = p.get('celular', '')[:12]
            lento(f"  {idx:<3}{nombre:<26}{cedula:<14}{celular}")
    
    linea()
    input("\nPresiona ENTER para volver al menú...")

if __name__ == "__main__":
    ejecutar_ver_favoritos()
