#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
import os
import re

ARCHIVO_DATOS = "personas.txt"

# Efecto visual tipo hacker
def lento(texto, delay=0.03):
    for c in texto:
        print(c, end='', flush=True)
        time.sleep(delay)
    print()

def linea():
    lento("═"*50, 0.01)

def cargar_datos():
    if not os.path.exists(ARCHIVO_DATOS):
        return []
    personas = []
    with open(ARCHIVO_DATOS, "r", encoding="utf-8") as f:
        bloques = f.read().strip().split("\n---REGISTRO---\n")
        for b in bloques:
            if b.strip():
                datos = {}
                for linea in b.strip().split("\n"):
                    if ":" in linea:
                        clave, valor = linea.split(":", 1)
                        datos[clave.strip()] = valor.strip()
                personas.append(datos)
    return personas

def guardar_datos(personas):
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
        for p in personas:
            for clave, valor in p.items():
                f.write(f"{clave}:{valor}\n")
            f.write("---REGISTRO---\n")
    return True

def ingresar_dato(pregunta):
    lento(pregunta)
    valor = input("➤ ").strip()
    return valor if valor else ""

def menu():
    linea()
    lento("      🄶🄴🅂🅃🄾🅁 🄳🄴 🄸🄽🄵🄾🅁🄼🄰🄲🄸🄾🄽", 0.05)
    linea()
    lento("  1 │ 📝 Guardar nueva persona")
    lento("  2 │ 📋 Ver TODAS las personas guardadas")
    lento("  3 │ 🔍 Buscar persona")
    lento("  0 │ 🚪 Salir del sistema")
    linea()
    opcion = input("➤ Selecciona una opción: ").strip()
    return opcion

def guardar_persona():
    linea()
    lento("       📝 NUEVO REGISTRO DE PERSONA", 0.05)
    linea()
    p = {}
    p["nombre_completo"] = ingresar_dato("Nombre y apellido completo: ")
    p["celular"] = ingresar_dato("Número de celular: ")
    p["donde_vive"] = ingresar_dato("¿Dónde vive? ")
    p["edad"] = ingresar_dato("¿Cuántos años tiene? ")
    p["donde_nacio"] = ingresar_dato("¿Dónde nació? ")
    p["donde_crio"] = ingresar_dato("¿Dónde se crió? ")
    p["informacion_extra"] = ingresar_dato("Información adicional: ")
    
    personas = cargar_datos()
    personas.append(p)
    guardar_datos(personas)
    
    linea()
    lento("  ✅ GUARDADO EXITOSO ✓", 0.05)
    linea()
    time.sleep(1.2)

def ver_todas():
    personas = cargar_datos()
    if not personas:
        lento("  ⚠️ No hay personas guardadas aún.", 0.03)
        return
    linea()
    lento(f"       📋 LISTA COMPLETA — Total: {len(personas)} personas", 0.05)
    linea()
    for i, p in enumerate(personas, 1):
        lento(f"  [{i}] → {p.get('nombre_completo', 'Sin nombre')}")
    linea()
    input("\nPresiona ENTER para volver al menú...")

def buscar_persona():
    personas = cargar_datos()
    if not personas:
        lento("  ⚠️ No hay personas guardadas aún.", 0.03)
        time.sleep(1)
        return
    
    linea()
    lento("       🔍 BUSCAR PERSONA", 0.05)
    linea()
    termino = ingresar_dato("Escribe nombre o número: ").lower()
    
    coincidencias = []
    for i, p in enumerate(personas, 1):
        nombre = p.get("nombre_completo", "").lower()
        celular = p.get("celular", "").lower()
        if termino in nombre or termino in celular:
            coincidencias.append((i, p))
    
    if not coincidencias:
        lento("  ❌ No se encontraron coincidencias.", 0.03)
        time.sleep(1)
        return
    
    linea()
    lento(f"  📋 Se encontraron {len(coincidencias)} coincidencia(s):", 0.03)
    for idx, (num, p) in enumerate(coincidencias, 1):
        lento(f"     [{idx}] → {p.get('nombre_completo', 'Sin nombre')}")
    linea()
    
    while True:
        seleccion = input("➤ Escribe el número para ver detalles: ").strip()
        if seleccion.isdigit() and 1 <= int(seleccion) <= len(coincidencias):
            _, p = coincidencias[int(seleccion)-1]
            break
        lento("  ⚠️ Número inválido. Intenta nuevamente.", 0.03)
    
    linea()
    lento("       📄 INFORMACIÓN COMPLETA", 0.05)
    linea()
    lento(f"  👤 Nombre completo:   {p.get('nombre_completo', '')}")
    lento(f"  📱 Celular:          {p.get('celular', '')}")
    lento(f"  🏡 Dónde vive:       {p.get('donde_vive', '')}")
    lento(f"  🎂 Edad:             {p.get('edad', '')}")
    lento(f"  📍 Dónde nació:      {p.get('donde_nacio', '')}")
    lento(f"  🌱 Dónde se crió:    {p.get('donde_crio', '')}")
    lento(f"  📝 Info adicional:   {p.get('informacion_extra', '')}")
    linea()
    input("\nPresiona ENTER para volver al menú...")

def main():
    os.system("clear")
    while True:
        os.system("clear")
        opcion = menu()
        if opcion == "1":
            guardar_persona()
        elif opcion == "2":
            ver_todas()
        elif opcion == "3":
            buscar_persona()
        elif opcion == "0":
            linea()
            lento("  👋 Saliendo del sistema... ¡Hasta luego!", 0.03)
            linea()
            time.sleep(0.8)
            break
        else:
            lento("  ⚠️ Opción no válida. Intenta nuevamente.", 0.03)
            time.sleep(1)

if __name__ == "__main__":
    main()
