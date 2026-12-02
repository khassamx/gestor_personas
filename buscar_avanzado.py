#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from funciones_aux import lento, linea, cargar_datos

def mostrar_detalle(persona):
    linea()
    lento("       📄 INFORMACIÓN COMPLETA", 0.05)
    linea()
    lento(f"  👤 Nombre completo:   {persona.get('nombre_completo', '')}")
    lento(f"  🆔 Cédula/Documento: {persona.get('numero_cedula', '')}")
    lento(f"  📱 Celular:          {persona.get('celular', '')}")
    lento(f"  🏡 Dirección:        {persona.get('donde_vive', '')}")
    lento(f"  🏘️ Barrio:           {persona.get('barrio', '')}")
    lento(f"  🌆 Ciudad:           {persona.get('ciudad', '')}")
    lento(f"  🌍 País:             {persona.get('pais', '')}")
    lento(f"  💼 Profesión:        {persona.get('profesion', '')}")
    linea()

def ejecutar_buscar_avanzado():
    personas = cargar_datos()
    
    if not personas:
        linea()
        lento("  ⚠️ No hay personas guardadas aún.", 0.03)
        linea()
        time.sleep(1.2)
        return
    
    linea()
    lento("       🔍 BÚSQUEDA AVANZADA", 0.05)
    linea()
    lento("  💡 Podés buscar por: nombre, cédula, ciudad, barrio, profesión...")
    lento("Escribe lo que querés encontrar: ")
    termino = input("➤ ").strip().lower()
    
    coincidencias = []
    campos_busqueda = [
        "nombre_completo", "numero_cedula", "celular",
        "donde_vive", "barrio", "ciudad", "pais",
        "profesion", "donde_nacio", "nacionalidad"
    ]
    
    for i, p in enumerate(personas, 1):
        for campo in campos_busqueda:
            valor = p.get(campo, "").lower()
            if termino and termino in valor:
                coincidencias.append((i, p))
                break
    
    if not coincidencias:
        linea()
        lento("  ❌ No se encontraron coincidencias.", 0.03)
        linea()
        time.sleep(1.2)
        return
    
    linea()
    lento(f"  📋 Se encontraron {len(coincidencias)} coincidencia(s):", 0.03)
    for idx, (_, p) in enumerate(coincidencias, 1):
        lento(f"     [{idx}] → {p.get('nombre_completo', 'Sin nombre')}")
    linea()
    
    while True:
        seleccion = input("➤ Número para ver detalles: ").strip()
        if seleccion.isdigit() and 1 <= int(seleccion) <= len(coincidencias):
            _, persona = coincidencias[int(seleccion) - 1]
            break
        lento("  ⚠️ Número inválido. Intenta nuevamente.\n", 0.03)
    
    mostrar_detalle(persona)
    input("\nPresiona ENTER para volver al menú...")

if __name__ == "__main__":
    ejecutar_buscar_avanzado()
