#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gestor de Usuarios — Sistema de registro y verificación
"""
import os
import json
import hashlib

# Ruta del archivo donde se guardan los usuarios
ARCHIVO = os.path.join(os.path.dirname(os.path.dirname(__file__)), "usuarios", "datos_usuarios.json")

# Asegurar que la carpeta exista
os.makedirs(os.path.dirname(ARCHIVO), exist_ok=True)

def _inicializar():
    """Crea el archivo si no existe"""
    if not os.path.exists(ARCHIVO):
        with open(ARCHIVO, "w", encoding="utf-8") as f:
            json.dump({}, f)

def _hash(texto):
    """Encripta la contraseña"""
    return hashlib.sha256(texto.encode()).hexdigest()

def cargar_usuarios():
    """Carga todos los usuarios desde el archivo JSON"""
    _inicializar()
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"⚠️ Error al cargar usuarios: {e}")
        return {}

def guardar_usuarios(usuarios):
    """Guarda todos los usuarios en el archivo JSON"""
    try:
        with open(ARCHIVO, "w", encoding="utf-8") as f:
            json.dump(usuarios, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"❌ Error al guardar usuarios: {e}")
        return False

def verificar_telegram(uid):
    """Verifica si un usuario de Telegram ya está registrado"""
    usuarios = cargar_usuarios()
    if uid in usuarios:
        return True, usuarios[uid].get("nombre", "Usuario")
    return False, None

def registrar(nombre_usuario, contraseña, id_telegram=""):
    """Registra un nuevo usuario"""
    _inicializar()
    usuarios = cargar_usuarios()
    
    # Verificar si ya existe ese ID de Telegram
    if id_telegram and id_telegram in usuarios:
        return False, "❌ Ya estás registrado"
    
    # Crear nuevo usuario
    usuarios[id_telegram] = {
        "nombre": nombre_usuario,
        "contraseña_hash": _hash(contraseña),
        "fecha_registro": __import__("datetime").datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    }
    
    if guardar_usuarios(usuarios):
        return True, f"✅ Bienvenido {nombre_usuario}! Tu cuenta ha sido creada exitosamente."
    return False, "❌ Error al guardar, intenta de nuevo."
