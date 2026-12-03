#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from funciones_aux import lento, linea, cargar_datos, guardar_datos

def ejecutar_favoritos():
    personas = cargar_datos()

    if not personas:
        linea()
        lento("  ⚠️ No hay personas guardadas aún.", 0.03)
        linea()
        time.sleep(1)
        return

    linea()
    lento("       ⭐ GESTIÓN DE FAVORITOS", 0.05)
    linea()
    lento("  Seleccioná una persona para marcar/desmarcar:")
    linea()
    
    for idx, p in enumerate(personas, 1):
        estrella = " ⭐" if p.get('favorito') else ""
        lento(f"  [{idx}] {p.get('nombre_completo', 'Sin nombre')}{estrella}")
    
    linea()
    while True:
        seleccion = input("➤ Número: ").strip()
        if seleccion.isdigit() and 1 <= int(seleccion) <= len(personas):
            i = int(seleccion) - 1
            personas[i]['favorito'] = not personas[i].get('favorito', False)
            guardar_datos(personas)
            linea()
            if personas[i]['favorito']:
                lento(f"  ✅ {personas[i]['nombre_completo']} → marcado como FAVORITO ⭐")
            else:
                lento(f"  ❌ {personas[i]['nombre_completo']} → quitado de favoritos")
            linea()
            time.sleep(1)
            break
        lento("  ⚠️ Número inválido. Intenta nuevamente.\n", 0.03)

if __name__ == "__main__":
    ejecutar_favoritos()
