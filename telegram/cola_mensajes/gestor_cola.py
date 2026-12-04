#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Cola de Mensajes
Guarda todos los mensajes en JSON para que no se pierdan
"""
import json
import os
from datetime import datetime

ARCHIVO_COLA = os.path.join(os.path.dirname(__file__), "mensajes_pendientes.json")

# Crear el archivo si no existe
if not os.path.exists(ARCHIVO_COLA):
    with open(ARCHIVO_COLA, "w", encoding="utf-8") as f:
        json.dump([], f)

def guardar_en_cola(tipo, uid, nombre_usuario, contenido, fecha):
    """Guardar un mensaje en la cola"""
    try:
        with open(ARCHIVO_COLA, "r", encoding="utf-8") as f:
            cola = json.load(f)
        
        mensaje = {
            "id": len(cola) + 1,
            "tipo": tipo,
            "uid": uid,
            "nombre_usuario": nombre_usuario,
            "contenido": contenido,
            "fecha_recibido": fecha,
            "procesado": False
        }
        
        cola.append(mensaje)
        
        with open(ARCHIVO_COLA, "w", encoding="utf-8") as f:
            json.dump(cola, f, ensure_ascii=False, indent=2)
        
        print(f"💾 Guardado en cola: {nombre_usuario} → {tipo}")
        return True
    except Exception as e:
        print(f"❌ Error al guardar en cola: {e}")
        return False

def obtener_pendientes():
    """Obtener todos los mensajes sin procesar"""
    try:
        with open(ARCHIVO_COLA, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ Error al leer cola: {e}")
        return []

def procesar_todos_al_encender():
    """Mostrar y limpiar la cola al encender el bot"""
    pendientes = obtener_pendientes()
    if pendientes:
        print(f"\n📥 Hay {len(pendientes)} mensaje(s) guardado(s):")
        for m in pendientes:
            print(f"  ├─ [{m['fecha_recibido']}] {m['nombre_usuario']}: {m['contenido'][:50]}")
        # Limpiar cola después de mostrar
        with open(ARCHIVO_COLA, "w", encoding="utf-8") as f:
            json.dump([], f)
    return len(pendientes)
