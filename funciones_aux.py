#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time

def lento(texto, velocidad=0.03):
    """Muestra texto de una vez, sin escribir letra por letra"""
    print(texto)

def linea():
    print("  ───────────────────────────────────────────────────────────")

def limpiar_pantalla():
    print("\033c", end="")

def ingresar_dato(etiqueta, valor_por_defecto=""):
    """Pide un dato al usuario"""
    if valor_por_defecto:
        respuesta = input(f"  {etiqueta} [{valor_por_defecto}]: ").strip()
        return respuesta if respuesta else valor_por_defecto
    return input(f"  {etiqueta}: ").strip()

def cargar_datos():
    try:
        with open("personas.txt", "r", encoding="utf-8") as f:
            lineas = f.readlines()
    except FileNotFoundError:
        return []
    
    personas = []
    for linea in lineas:
        if not linea.strip():
            continue
        partes = linea.strip().split(" | ")
        p = {}
        for parte in partes:
            if ": " in parte:
                clave, valor = parte.split(": ", 1)
                p[clave] = valor
        personas.append(p)
    return personas

def guardar_datos(personas):
    with open("personas.txt", "w", encoding="utf-8") as f:
        for p in personas:
            partes = []
            for clave, valor in p.items():
                if valor:
                    partes.append(f"{clave}: {valor}")
            f.write(" | ".join(partes) + "\n")
