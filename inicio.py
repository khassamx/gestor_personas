#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from funciones_aux import lento, linea, limpiar_pantalla

def pantalla_inicio():
    limpiar_pantalla()
    print("")
    print("  ██╗  ██╗ █████╗ ██████╗ ███████╗")
    print("  ██║ ██╔╝██╔══██╗██╔══██╗██╔════╝")
    print("  █████╔╝ ███████║██████╔╝███████╗")
    print("  ██╔═██╗ ██╔══██║██╔═══╝ ╚════██║")
    print("  ██║  ██╗██║  ██║██║     ███████║")
    print("  ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     ╚══════╝")
    print("")
    print("      GESTOR DE INFORMACIÓN PERSONAL")
    print("           🄺🄰🄾🅂 — Versión 1.0")
    linea()
    time.sleep(0.5)

def pedir_contraseña():
    CONTRASEÑA_CORRECTA = "kaos2026"
    
    pantalla_inicio()
    
    try:
        import termios, sys
        print("  🔒 ACCESO RESTRINGIDO")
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
        contraseña = getpass("➤ ")
    
    if contraseña == CONTRASEÑA_CORRECTA:
        linea()
        print("  ✅ ACCESO CONCEDIDO")
        linea()
        time.sleep(0.3)
        return True
    else:
        linea()
        print("  ❌ CLAVE INCORRECTA")
        linea()
        time.sleep(1)
        return False

if __name__ == "__main__":
    pedir_contraseña()
