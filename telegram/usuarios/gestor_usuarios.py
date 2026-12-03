#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import hashlib

ARCHIVO_USUARIOS = os.path.join(os.path.dirname(__file__), "usuarios.txt")
ADMIN_USER = "creador"
ADMIN_PASS = "KaosAdmin2026"  # ← Tu contraseña de administrador

def inicializar_archivo():
    if not os.path.exists(ARCHIVO_USUARIOS):
        with open(ARCHIVO_USUARIOS, "w", encoding="utf-8") as f:
            pass

def hash_contraseña(texto):
    return hashlib.sha256(texto.encode()).hexdigest()

def registrar_usuario(nombre_usuario, contraseña, id_telegram=""):
    inicializar_archivo()
    
    with open(ARCHIVO_USUARIOS, "r", encoding="utf-8") as f:
        lineas = f.readlines()
    
    for linea in lineas:
        partes = linea.strip().split(" | ")
        if partes[0] == nombre_usuario:
            return False, "❌ Ese nombre de usuario ya existe"
        if len(partes) >= 3 and partes[2] == str(id_telegram):
            return False, "❌ Ese ID de Telegram ya está registrado"
    
    nuevo = f"{nombre_usuario} | {hash_contraseña(contraseña)} | {id_telegram}\n"
    with open(ARCHIVO_USUARIOS, "a", encoding="utf-8") as f:
        f.write(nuevo)
    return True, "✅ Usuario registrado correctamente"

def verificar_usuario(nombre_usuario, contraseña):
    inicializar_archivo()
    hash_pass = hash_contraseña(contraseña)
    
    if nombre_usuario == ADMIN_USER and contraseña == ADMIN_PASS:
        return True, True  # (acceso_ok, es_administrador)
    
    with open(ARCHIVO_USUARIOS, "r", encoding="utf-8") as f:
        for linea in f:
            if not linea.strip():
                continue
            partes = linea.strip().split(" | ")
            if partes[0] == nombre_usuario and partes[1] == hash_pass:
                return True, False
    return False, False

def verificar_por_telegram(id_telegram):
    """Verifica si un ID de Telegram está registrado"""
    inicializar_archivo()
    with open(ARCHIVO_USUARIOS, "r", encoding="utf-8") as f:
        for linea in f:
            if not linea.strip():
                continue
            partes = linea.strip().split(" | ")
            if len(partes) >= 3 and partes[2] == str(id_telegram):
                return True, partes[0]
    return False, None

def cambiar_contraseña(nombre_usuario, contraseña_actual, nueva_contraseña):
    inicializar_archivo()
    
    ok, _ = verificar_usuario(nombre_usuario, contraseña_actual)
    if not ok:
        return False, "❌ Contraseña actual incorrecta"
    
    if nombre_usuario == ADMIN_USER:
        return False, "⚠️ No se puede cambiar la cuenta de administrador desde el bot"
    
    lineas_nuevas = []
    with open(ARCHIVO_USUARIOS, "r", encoding="utf-8") as f:
        for linea in f:
            if not linea.strip():
                continue
            partes = linea.strip().split(" | ")
            if partes[0] == nombre_usuario:
                partes[1] = hash_contraseña(nueva_contraseña)
                linea = " | ".join(partes) + "\n"
            lineas_nuevas.append(linea)
    
    with open(ARCHIVO_USUARIOS, "w", encoding="utf-8") as f:
        f.writelines(lineas_nuevas)
    return True, "✅ Contraseña cambiada correctamente"

def es_admin_telegram(id_telegram):
    """Verifica si es el creador"""
    # Podés agregar tu ID de Telegram acá
    TU_ID = ""  # ← Escribí /miid a @getidsbot para saber tu ID
    return str(id_telegram) == str(TU_ID)
