#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Funciones del Sistema
Se conecta con el main.py principal
"""
from funciones_aux import cargar_datos, guardar_datos, linea

def opcion_guardar():
    from sistema.guardar import guardar_persona
    guardar_persona()

def opcion_ver_todas():
    from sistema.ver_todas import ver_todas
    ver_todas()

def opcion_buscar():
    from sistema.buscar import buscar_persona
    buscar_persona()

def opcion_modificar():
    from sistema.modificar import modificar_persona
    modificar_persona()

def opcion_eliminar():
    from sistema.eliminar import eliminar_registro
    eliminar_registro()

def opcion_favoritos():
    from sistema.favoritos import gestionar_favoritos
    gestionar_favoritos()

def opcion_respaldar():
    from sistema.respaldar import hacer_respaldo
    hacer_respaldo()

def opcion_restaurar():
    from sistema.restaurar import restaurar_datos
    restaurar_datos()

def opcion_ocr():
    from sistema.ocr_imagenes import leer_desde_imagen
    leer_desde_imagen()
