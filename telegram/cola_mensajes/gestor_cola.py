#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gestor de mensajes pendientes
Cuando el bot se apaga, todo se guarda acá. Al encender, se procesa automáticamente
"""
import os
import json
from datetime import datetime

ARCHIVO_COLA = os.path.join(os.path.dirname(__file__), "cola_pendientes.json")

def _asegurar_archivo():
    if not os.path.exists(ARCHIVO_COLA):
        with open(ARCHIVO_COLA, "w", encoding="utf-8") as f:
            json.dump([], f)

def guardar_en_cola(tipo, id_usuario, nombre_usuario, contenido, fecha=None):
    """Guarda un mensaje/imagen que llegó mientras el bot estaba apagado"""
    _asegurar_archivo()
    if not fecha:
        fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    
    mensaje = {
        "tipo": tipo,  # "texto" o "imagen"
        "id_usuario": str(id_usuario),
        "nombre_usuario": nombre_usuario,
        "contenido": contenido,
        "fecha_recibido": fecha,
        "procesado": False
    }
    
    with open(ARCHIVO_COLA, "r", encoding="utf-8") as f:
        cola = json.load(f)
    
    cola.append(mensaje)
    
    with open(ARCHIVO_COLA, "w", encoding="utf-8") as f:
        json.dump(cola, f, ensure_ascii=False, indent=2)
    
    print(f"  📥 Guardado en cola: {nombre_usuario} — {tipo}")

def obtener_pendientes(id_usuario=None):
    """Trae los mensajes pendientes, opcionalmente de un usuario específico"""
    _asegurar_archivo()
    with open(ARCHIVO_COLA, "r", encoding="utf-8") as f:
        cola = json.load(f)
    
    if id_usuario:
        return [m for m in cola if not m["procesado"] and m["id_usuario"] == str(id_usuario)]
    return [m for m in cola if not m["procesado"]]

def marcar_como_procesado(id_usuario, tipo, contenido=None):
    """Marca un mensaje como ya procesado"""
    _asegurar_archivo()
    with open(ARCHIVO_COLA, "r", encoding="utf-8") as f:
        cola = json.load(f)
    
    for m in cola:
        if not m["procesado"] and m["id_usuario"] == str(id_usuario) and m["tipo"] == tipo:
            if contenido is None or m["contenido"] == contenido:
                m["procesado"] = True
    
    with open(ARCHIVO_COLA, "w", encoding="utf-8") as f:
        json.dump(cola, f, ensure_ascii=False, indent=2)

def procesar_todos_al_encender():
    """Se ejecuta AUTOMÁTICAMENTE al prender el bot — procesa todo lo pendiente"""
    pendientes = obtener_pendientes()
    if not pendientes:
        return 0
    
    print(f"\n  ⏳ Hay {len(pendientes)} mensajes pendientes por procesar...")
    return len(pendientes)

def limpiar_procesados():
    """Borra lo que ya fue procesado (opcional)"""
    _asegurar_archivo()
    with open(ARCHIVO_COLA, "r", encoding="utf-8") as f:
        cola = json.load(f)
    
    cola = [m for m in cola if not m["procesado"]]
    
    with open(ARCHIVO_COLA, "w", encoding="utf-8") as f:
        json.dump(cola, f, ensure_ascii=False, indent=2)
