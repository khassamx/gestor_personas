#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re

def limpiar(texto):
    return re.sub(r'\s+', ' ', texto).strip()

def extraer(texto):
    datos = {
        "nombre_completo": "",
        "numero_cedula": "",
        "celular": "",
        "informacion_extra": "",
    }
    t = limpiar(texto)
    lineas = t.split("\n")
    
    ci = re.search(r'(?:cedula|ci|c\.i|identidad)[:\s]*([\d\.-]+)', t, re.I)
    if ci: datos["numero_cedula"] = re.sub(r'[.\-]','',ci.group(1))
    
    cel = re.search(r'(?:celular|teléfono|tel|móvil)[:\s]*(09\d[\d\s\-]{7,})', t, re.I)
    if cel: datos["celular"] = re.sub(r'[\s\-]','',cel.group(1))
    
    for l in lineas:
        if len(l)>8 and not any(c.isdigit() for c in l):
            if not datos["nombre_completo"]:
                datos["nombre_completo"] = l.strip()
                break
    
    entidades = ["BANCO","COOPERATIVA","EMPRESA","CAJA","FINANCIERA"]
    for l in lineas:
        for e in entidades:
            if e in l.upper():
                datos["informacion_extra"] = l.strip()
                break
    return datos
