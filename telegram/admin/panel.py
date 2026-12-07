#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Panel de Administración
Verifica permisos de acceso del administrador
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

try:
    from info_telegram import TU_ID_TELEGRAM
except ImportError:
    # Valor por defecto si no encuentra el archivo
    TU_ID_TELEGRAM = "8688232119"


def es_admin(id_telegram):
    """Verifica si un ID de Telegram corresponde al administrador"""
    return str(id_telegram) == str(TU_ID_TELEGRAM)
