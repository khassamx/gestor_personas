#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import hashlib

ARCHIVO = os.path.join(os.path.dirname(__file__), "usuarios.txt")
ADMIN_USER = "creador"
ADMIN_PASS = "KaosAdmin2026"

def _inicializar():
    if not os.path.exists(ARCHIVO):
        open(ARCHIVO, "w", encoding="utf-8").close()

def _hash(texto):
    return hashlib.sha256(texto.encode()).hexdigest()

def registrar(nombre_usuario, contraseña, id_telegram=""):
    _inicializar()
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        for linea in f:
            partes = linea.strip().split(" | ")
            if partes[0] == nombre_usuario:
                return False, "❌ Usuario ya existe"
    with open(ARCHIVO, "a", encoding="utf-8") as f:
        f.write(f"{nombre_usuario} | {_hash(contraseña)} | {id_telegram}\n")
    return True, "✅ Registrado correctamente"

def verificar_telegram(id_telegram):
    _inicializar()
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        for linea in f:
            partes = linea.strip().split(" | ")
            if len(partes)>=3 and partes[2]==str(id_telegram):
                return True, partes[0]
    return False, None

def cambiar_clave(nombre_usuario, clave_actual, clave_nueva):
    _inicializar()
    if nombre_usuario == ADMIN_USER:
        return False, "❌ No se puede cambiar la cuenta de admin"
    ok, _ = verificar_usuario(nombre_usuario, clave_actual)
    if not ok:
        return False, "❌ Contraseña actual incorrecta"
    lineas = []
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        for linea in f:
            partes = linea.strip().split(" | ")
            if partes[0] == nombre_usuario:
                partes[1] = _hash(clave_nueva)
                linea = " | ".join(partes)+"\n"
            lineas.append(linea)
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        f.writelines(lineas)
    return True, "✅ Contraseña cambiada"

def verificar_usuario(nombre_usuario, contraseña):
    _inicializar()
    if nombre_usuario == ADMIN_USER and contraseña == ADMIN_PASS:
        return True, True
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        for linea in f:
            partes = linea.strip().split(" | ")
            if partes[0]==nombre_usuario and partes[1]==_hash(contraseña):
                return True, False
    return False, False

def listar_todos():
    _inicializar()
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        return f.read()

def es_admin(id_telegram):
    from info_telegram import TU_ID_TELEGRAM
    return str(id_telegram) == str(TU_ID_TELEGRAM)
