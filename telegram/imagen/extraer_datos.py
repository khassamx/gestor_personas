#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Extracción de Datos desde Texto
Analiza texto reconocido por OCR y extrae información estructurada
"""
import re

def limpiar(texto):
    """Elimina espacios y saltos de línea innecesarios"""
    return re.sub(r'\s+', ' ', texto).strip()

def extraer(texto):
    """Extrae campos del texto y devuelve un diccionario con los datos"""
    datos = {
        "nombre_completo": "",
        "numero_cedula": "",
        "celular": "",
        "direccion": "",
        "informacion_extra": ""
    }
    
    t = limpiar(texto)
    lineas = texto.split("\n")
    
    # ─────────────────────────────────────
    # 🪪 NÚMERO DE CÉDULA / DOCUMENTO
    # ─────────────────────────────────────
    ci = re.search(r'(?:cedula|ci|c\.i\.|identidad|documento|n[úu]mero)[:\s]*([\d\.\-]+)', t, re.I)
    if ci:
        datos["numero_cedula"] = re.sub(r'[\.\-]', '', ci.group(1))
    
    # ─────────────────────────────────────
    # 📱 CELULAR / TELÉFONO
    # ─────────────────────────────────────
    cel = re.search(r'(?:celular|tel[ée]fono|tel|m[óo]vil)[:\s]*(09\d[\d\s\-]{7,})', t, re.I)
    if cel:
        datos["celular"] = re.sub(r'[\s\-]', '', cel.group(1))
    
    # ─────────────────────────────────────
    # 🏷️ NOMBRE COMPLETO
    # ─────────────────────────────────────
    # Buscar líneas que parecen un nombre (más de 8 caracteres, no solo números)
    for linea in lineas:
        linea = linea.strip()
        if len(linea) > 8 and not all(c.isdigit() for c in linea):
            if not datos["nombre_completo"]:
                # Filtrar líneas que no son nombres
                excluir = ["cedula", "ci", "direccion", "celular", "tel[ée]fono", "n[úu]mero", "estado", "sexo", "fecha"]
                if not any(re.search(palabra, linea, re.I) for palabra in excluir):
                    datos["nombre_completo"] = linea
                    break
    
    # ─────────────────────────────────────
    # 🏡 DIRECCIÓN
    # ─────────────────────────────────────
    dir_res = re.search(r'(?:direcci[óo]n|domicilio|residencia)[:\s]*(.+?)(?=\s{2,}|$)', t, re.I)
    if dir_res:
        datos["direccion"] = dir_res.group(1).strip()
    
    # ─────────────────────────────────────
    # 📝 INFORMACIÓN EXTRA
    # ─────────────────────────────────────
    # Guardar el resto del texto limpio como información adicional
    datos["informacion_extra"] = t
    
    return datos
