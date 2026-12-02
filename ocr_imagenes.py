#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
from funciones_aux import lento, linea, cargar_datos, guardar_datos

try:
    from PIL import Image
    import pytesseract
    pytesseract.pytesseract.tesseract_cmd = '/data/data/com.termux/files/usr/bin/tesseract'
except ImportError:
    lento("  ⚠️ Faltan librerías. Ejecuta: pip install pytesseract pillow", 0.03)
    exit()

CARPETA_IMAGENES = "imagenes_subidas"
os.makedirs(CARPETA_IMAGENES, exist_ok=True)

def listar_imagenes():
    imagenes = [f for f in os.listdir(CARPETA_IMAGENES) 
                if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    return imagenes

def extraer_datos_del_texto(texto):
    datos = {}
    
    # Buscar nombre completo (patrones comunes)
    nombre_match = re.search(r'(?:nombre|titular|señor|señora)[:\s]+([A-ZÁ-Ž][A-ZÁ-Ž\s]{4,})', texto, re.IGNORECASE)
    if nombre_match:
        datos["nombre_completo"] = nombre_match.group(1).strip()
    
    # Buscar cédula / documento
    ci_match = re.search(r'(?:cedula|ci|c\.i|documento|id)[:\s]*([\d\.-]{6,12})', texto, re.IGNORECASE)
    if ci_match:
        datos["numero_cedula"] = ci_match.group(1).replace('.', '').replace('-', '')
    
    # Buscar teléfono/celular (formato Paraguay +595 o 09)
    tel_match = re.search(r'(?:celular|telefono|tel)[:\s]*(\+?[\d\s-]{8,14})', texto, re.IGNORECASE)
    if tel_match:
        datos["celular"] = tel_match.group(1).strip()
    
    # Buscar dirección
    dir_match = re.search(r'(?:direccion|domicilio|dirección)[:\s]+(.+)', texto, re.IGNORECASE)
    if dir_match:
        datos["donde_vive"] = dir_match.group(1).strip()
    
    return datos

def ejecutar_leer_imagen():
    linea()
    lento("       📷 LEER DATOS DESDE IMAGEN", 0.05)
    linea()
    
    imagenes = listar_imagenes()
    
    if not imagenes:
        lento(f"  📂 Poné tus imágenes en la carpeta: {CARPETA_IMAGENES}/", 0.03)
        lento("  Formatos soportados: .jpg, .jpeg, .png", 0.03)
        linea()
        lento("  💡 Cómo hacerlo: desde tu galería compartí la imagen →", 0.03)
        lento("     copiala a la carpeta indicada y volvé a intentar.", 0.03)
        linea()
        input("Presiona ENTER para volver...")
        return
    
    lento("  📋 Imágenes disponibles:")
    for i, img in enumerate(imagenes, 1):
        lento(f"     [{i}] → {img}")
    linea()
    
    seleccion = input("➤ Número de la imagen a procesar: ").strip()
    if not seleccion.isdigit() or not (1 <= int(seleccion) <= len(imagenes)):
        lento("  ⚠️ Número inválido.", 0.03)
        time.sleep(1)
        return
    
    archivo = imagenes[int(seleccion) - 1]
    ruta = os.path.join(CARPETA_IMAGENES, archivo)
    
    lento(f"  🔍 Procesando: {archivo}...", 0.03)
    try:
        imagen = Image.open(ruta)
        texto = pytesseract.image_to_string(imagen, lang='spa')
        lento("  ✅ Texto extraído correctamente ✓", 0.03)
    except Exception as e:
        lento(f"  ❌ Error al leer: {str(e)}", 0.03)
        time.sleep(1.5)
        return
    
    linea()
    lento("  📝 Texto encontrado:")
    print("  " + "-" * 46)
    for linea_texto in texto.strip().split("\n")[:10]:
        lento(f"  {linea_texto}", 0.02)
    print("  " + "-" * 46)
    
    datos = extraer_datos_del_texto(texto)
    
    if datos:
        linea()
        lento("  ✅ Datos detectados automáticamente:")
        for clave, valor in datos.items():
            lento(f"     → {clave}: {valor}")
        
        lento("\n  ⚠️ Revisá y completá lo que falte:")
        linea()
        
        p = {}
        p["nombre_completo"]    = input(f"  Nombre completo [{datos.get('nombre_completo', '')}]: ").strip() or datos.get('nombre_completo', '')
        p["numero_cedula"]      = input(f"  Cédula [{datos.get('numero_cedula', '')}]: ").strip() or datos.get('numero_cedula', '')
        p["celular"]            = input(f"  Celular [{datos.get('celular', '')}]: ").strip() or datos.get('celular', '')
        p["donde_vive"]         = input(f"  Dirección [{datos.get('donde_vive', '')}]: ").strip() or datos.get('donde_vive', '')
        p["barrio"]             = input("  Barrio: ").strip()
        p["ciudad"]             = input("  Ciudad: ").strip()
        p["edad"]               = input("  Edad: ").strip()
        p["informacion_extra"]  = input("  Info adicional: ").strip()
        
        personas = cargar_datos()
        personas.append(p)
        guardar_datos(personas)
        
        linea()
        lento("  ✅ DATOS GUARDADOS DESDE IMAGEN ✓", 0.05)
    else:
        lento("  ⚠️ No se detectaron datos automáticamente.", 0.03)
        lento("  Podés ingresarlos manualmente en la Opción 1.", 0.03)
    
    linea()
    input("Presiona ENTER para volver al menú...")

if __name__ == "__main__":
    ejecutar_leer_imagen()
