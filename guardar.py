#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from funciones_aux import lento, linea, cargar_datos, guardar_datos, ingresar_dato

def ejecutar_guardar():
    linea()
    lento("       📝 NUEVO REGISTRO DE PERSONA", 0.05)
    linea()
    
    p = {}
    p["nombre_completo"]    = ingresar_dato("1. Nombre y apellido completo: ")
    p["numero_cedula"]      = ingresar_dato("2. Número de Cédula / Documento: ")
    p["celular"]            = ingresar_dato("3. Número de celular: ")
    p["telefono_fijo"]      = ingresar_dato("4. Teléfono fijo: ")
    p["correo_electronico"] = ingresar_dato("5. Correo electrónico: ")
    p["fecha_nacimiento"]   = ingresar_dato("6. Fecha de nacimiento (dd/mm/aaaa): ")
    p["edad"]               = ingresar_dato("7. Edad: ")
    p["estado_civil"]       = ingresar_dato("8. Estado civil: ")
    p["profesion"]          = ingresar_dato("9. Profesión / Ocupación: ")
    p["donde_vive"]         = ingresar_dato("10. Dirección actual / Dónde vive: ")
    p["barrio"]             = ingresar_dato("11. Barrio / Zona: ")
    p["ciudad"]             = ingresar_dato("12. Ciudad / Localidad: ")
    p["pais"]               = ingresar_dato("13. País: ")
    p["donde_nacio"]        = ingresar_dato("14. Dónde nació (Ciudad, País): ")
    p["donde_crio"]         = ingresar_dato("15. Dónde se crió: ")
    p["nacionalidad"]       = ingresar_dato("16. Nacionalidad: ")
    p["informacion_extra"]  = ingresar_dato("17. Información adicional / Observaciones: ")
    
    personas = cargar_datos()
    personas.append(p)
    guardar_datos(personas)
    
    linea()
    lento("  ✅ GUARDADO EXITOSO ✓", 0.05)
    linea()
    time.sleep(1.2)

if __name__ == "__main__":
    ejecutar_guardar()
