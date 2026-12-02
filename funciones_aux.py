#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
import os

ARCHIVO_DATOS = "personas.txt"

# Efecto visual tipo hacker
def lento(texto, delay=0.03):
    for c in texto:
        print(c, end='', flush=True)
        time.sleep(delay)
    print()

def linea():
    lento("═"*50, 0.01)

def limpiar_pantalla():
    os.system("clear")

# Leer todas las personas guardadas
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

# Guardar lista completa al archivo
def guardar_datos(personas):
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
        for p in personas:
            for clave, valor in p.items():
                f.write(f"{clave}:{valor}\n")
            f.write("---REGISTRO---\n")
    return True

# Pedir un dato al usuario (vacío = aceptar sin guardar nada)
def ingresar_dato(pregunta):
    lento(pregunta)
    valor = input("➤ ").strip()
    return valor
