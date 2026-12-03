#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from funciones_aux import lento, linea, cargar_datos

def mostrar_detalle(persona):
    linea()
    lento("       📄 INFORMACIÓN COMPLETA", 0.05)
    linea()
    lento(f"  👤 Nombre completo:   {persona.get('nombre_completo', '')}")
    lento(f"  🆔 Cédula/N°:        {persona.get('numero_cedula', '')}")
    lento(f"  📱 Celular:          {persona.get('celular', '')}")
    lento(f"  🏡 Dónde vive:       {persona.get('donde_vive', '')}")
    lento(f"  🏘️ Barrio:           {persona.get('barrio', '')}")
    lento(f"  🌆 Ciudad:           {persona.get('ciudad', '')}")
    lento(f"  🎂 Edad:             {persona.get('edad', '')}")
    lento(f"  💼 Profesión:        {persona.get('profesion', '')}")
    lento(f"  📝 Info adicional:   {persona.get('informacion_extra', '')}")
    linea()

def ejecutar_buscar():
    personas = cargar_datos()

    if not personas:
        linea()
        lento("  ⚠️ No hay personas guardadas aún.", 0.03)
        linea()
        time.sleep(1)
        return

    linea()
    lento("       🔍 BUSCAR PERSONA", 0.05)
    linea()
    lento("Escribe nombre, cédula o número de celular: ")
    termino = input("➤ ").strip().lower()

    coincidencias = []
    for i, p in enumerate(personas, 1):
        nombre = p.get("nombre_completo", "").lower()
        celular = p.get("celular", "").lower()
        cedula = p.get("numero_cedula", "").lower()
        if termino in nombre or termino in celular or termino in cedula:
            coincidencias.append((i, p))

    if not coincidencias:
        linea()
        lento("  ❌ No se encontraron coincidencias.", 0.03)
        linea()
        time.sleep(1)
        return

    linea()
    lento(f"  📋 Se encontraron {len(coincidencias)} coincidencia(s):", 0.03)
    for idx, (_, p) in enumerate(coincidencias, 1):
        lento(f"     [{idx}] → {p.get('nombre_completo', 'Sin nombre')}")
    linea()

    while True:
        lento("Escribe el número para ver los detalles: ")
        seleccion = input("➤ ").strip()
        if seleccion.isdigit() and 1 <= int(seleccion) <= len(coincidencias):
            _, persona = coincidencias[int(seleccion) - 1]
            break
        lento("  ⚠️ Número inválido. Intenta nuevamente.\n", 0.03)

    mostrar_detalle(persona)
    input("\nPresiona ENTER para volver al menú...")

if __name__ == "__main__":
    ejecutar_buscar()
