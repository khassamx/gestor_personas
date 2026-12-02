#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from funciones_aux import lento, linea, cargar_datos, guardar_datos, ingresar_dato

def ejecutar_guardar():
    linea()
    lento("       📝 NUEVO REGISTRO DE PERSONA", 0.05)
    linea()
    
    p = {}
    p["nombre_completo"] = ingresar_dato("Nombre y apellido completo: ")
    p["celular"] = ingresar_dato("Número de celular: ")
    p["donde_vive"] = ingresar_dato("¿Dónde vive? ")
    p["edad"] = ingresar_dato("¿Cuántos años tiene? ")
    p["donde_nacio"] = ingresar_dato("¿Dónde nació? ")
    p["donde_crio"] = ingresar_dato("¿Dónde se crió? ")
    p["informacion_extra"] = ingresar_dato("Información adicional: ")
    
    personas = cargar_datos()
    personas.append(p)
    guardar_datos(personas)
    
    linea()
    lento("  ✅ GUARDADO EXITOSO ✓", 0.05)
    linea()
    time.sleep(1.2)

if __name__ == "__main__":
    ejecutar_guardar()
