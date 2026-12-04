#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import os
from datetime import datetime

ARCHIVO_COLA = os.path.join(os.path.dirname(__file__), "mensajes_pendientes.json")

if not os.path.exists(ARCHIVO_COLA):
    with open(ARCHIVO_COLA, "w", encoding="utf-8") as f:
        json.dump([], f)

def guardar_en_cola(tipo, uid, nombre, contenido, fecha):
    with open(ARCHIVO_COLA, "r", encoding="utf-8") as f:
        cola = json.load(f)
    cola.append({
        "tipo": tipo,
        "uid": uid,
        "nombre_usuario": nombre,
        "contenido": contenido,
        "fecha_recibido": fecha
    })
    with open(ARCHIVO_COLA, "w", encoding="utf-8") as f:
        json.dump(cola, f, ensure_ascii=False, indent=2)

def obtener_pendientes():
    with open(ARCHIVO_COLA, "r", encoding="utf-8") as f:
        return json.load(f)

def procesar_todos_al_encender():
    pendientes = obtener_pendientes()
    if pendientes:
        print(f"📥 {len(pendientes)} mensajes en cola procesados")
        with open(ARCHIVO_COLA, "w", encoding="utf-8") as f:
            json.dump([], f)
    return len(pendientes)
