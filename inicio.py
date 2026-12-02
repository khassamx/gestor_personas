#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
import os
from funciones_aux import lento, linea, limpiar_pantalla

def pantalla_inicio():
    limpiar_pantalla()
    lento("  ██╗  ██╗ █████╗ ██████╗ ███████╗", 0.06)
    lento("  ██║ ██╔╝██╔══██╗██╔══██╗██╔════╝", 0.06)
    lento("  █████╔╝ ███████║██████╔╝███████╗", 0.06)
    lento("  ██╔═██╗ ██╔══██║██╔═══╝ ╚════██║", 0.06)
    lento("  ██║  ██╗██║  ██║██║     ███████║", 0.06)
    lento("  ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     ╚══════╝", 0.06)
    print()
    lento("      GESTOR DE INFORMACIÓN PERSONAL", 0.05)
    lento("           VERSIÓN KAOS 1.0", 0.05)
    linea()
    time.sleep(1.5)

def pedir_contraseña():
    CONTRASEÑA_CORRECTA = "kaos2026"  # ← Podés cambiar esta clave
    
    intentos = 0
    max_intentos = 3
    
    while intentos < max_intentos:
        limpiar_pantalla()
        pantalla_inicio()
        lento("  🔒 ACCESO RESTRINGIDO — INGRESE CLAVE", 0.04)
        linea()
        
        try:
            import termios, sys
            lento("  Clave de acceso: ")
            contraseña = ""
            fd = sys.stdin.fileno()
            old = termios.tcgetattr(fd)
            try:
                tty = termios.tcgetattr(fd)
                tty[3] &= ~termios.ECHO
                termios.tcsetattr(fd, termios.TCSADRAIN, tty)
                contraseña = input()
            finally:
                termios.tcsetattr(fd, termios.TCSADRAIN, old)
        except:
            import getpass
            contraseña = getpass.getpass("➤ ")
        
        if contraseña == CONTRASEÑA_CORRECTA:
            linea()
            lento("  ✅ ACCESO CONCEDIDO — Bienvenido al sistema", 0.04)
            linea()
            time.sleep(1)
            return True
        else:
            intentos += 1
            lento(f"  ❌ Clave incorrecta. Intento {intentos}/{max_intentos}", 0.03)
            time.sleep(1)
    
    limpiar_pantalla()
    linea()
    lento("  🚪 ACCESO DENEGADO — Demasiados intentos fallidos", 0.03)
    linea()
    time.sleep(2)
    return False

if __name__ == "__main__":
    pedir_contraseña()
