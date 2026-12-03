#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Correo
Se conecta con el main.py principal
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

def gestor_correo():
    print("\n  📧 Sistema de Correo")
    print("  ⚙️ Configuración pendiente...")
    # Acá vas a conectar tu sistema de correo

if __name__ == "__main__":
    gestor_correo()
