#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
from funciones_aux import lento, linea, cargar_datos, guardar_datos, ingresar_dato

def mostrar_detalle(persona):
    linea()
    lento("       📋 DATOS ACTUALES", 0.05)
    linea()
    lento(f"  1.  Nombre completo:   {persona.get('nombre_completo', '')}")
    lento(f"  2.  Cédula/Documento: {persona.get('numero_cedula', '')}")
    lento(f"  3.  Celular:          {persona.get('celular', '')}")
    lento(f"  4.  Teléfono fijo:    {persona.get('telefono_fijo', '')}")
    lento(f"  5.  Correo:           {persona.get('correo_electronico', '')}")
    lento(f"  6.  F. Nacimiento:    {persona.get('fecha_nacimiento', '')}")
    lento(f"  7.  Edad:             {persona.get('edad', '')}")
    lento(f"  8.  Estado civil:     {persona.get('estado_civil', '')}")
    lento(f"  9.  Profesión:        {persona.get('profesion', '')}")
    lento(f" 10.  Dónde vive:       {persona.get('donde_vive', '')}")
    lento(f" 11.  Barrio:           {persona.get('barrio', '')}")
    lento(f" 12.  Ciudad:           {persona.get('ciudad', '')}")
    lento(f" 13.  País:             {persona.get('pais', '')}")
    lento(f" 14.  Dónde nació:      {persona.get('donde_nacio', '')}")
    lento(f" 15.  Dónde se crió:    {persona.get('donde_crio', '')}")
    lento(f" 16.  Nacionalidad:     {persona.get('nacionalidad', '')}")
    lento(f" 17.  Info adicional:   {persona.get('informacion_extra', '')}")
    linea()

def ejecutar_modificar():
    personas = cargar_datos()
    
    if not personas:
        linea()
        lento("  ⚠️ No hay personas guardadas aún.", 0.03)
        linea()
        time.sleep(1.2)
        return
    
    linea()
    lento("       ✏️ MODIFICAR INFORMACIÓN", 0.05)
    linea()
    lento("Escribe nombre o cédula de la persona a modificar: ")
    termino = input("➤ ").strip().lower()
    
    coincidencias = []
    for i, p in enumerate(personas, 1):
        nombre = p.get("nombre_completo", "").lower()
        cedula = p.get("numero_cedula", "").lower()
        if termino in nombre or termino in cedula:
            coincidencias.append((i, p))
    
    if not coincidencias:
        linea()
        lento("  ❌ No se encontraron coincidencias.", 0.03)
        linea()
        time.sleep(1.2)
        return
    
    linea()
    lento(f"  📋 Se encontraron {len(coincidencias)} coincidencia(s):", 0.03)
    for idx, (_, p) in enumerate(coincidencias, 1):
        lento(f"     [{idx}] → {p.get('nombre_completo', 'Sin nombre')} | C.I: {p.get('numero_cedula', '---')}")
    linea()
    
    while True:
        seleccion = input("➤ Escribe el número de la persona a editar: ").strip()
        if seleccion.isdigit() and 1 <= int(seleccion) <= len(coincidencias):
            indice_lista, persona = coincidencias[int(seleccion) - 1]
            indice_real = indice_lista - 1
            break
        lento("  ⚠️ Número inválido. Intenta nuevamente.\n", 0.03)
    
    mostrar_detalle(persona)
    lento("\n  💡 Deja VACÍO y presiona ENTER para NO cambiar ese dato")
    linea()
    
    p = personas[indice_real]
    p["nombre_completo"]    = ingresar_dato(f"1. Nombre completo [{p.get('nombre_completo','')}]: ") or p.get("nombre_completo", "")
    p["numero_cedula"]      = ingresar_dato(f"2. Cédula/Documento [{p.get('numero_cedula','')}]: ") or p.get("numero_cedula", "")
    p["celular"]            = ingresar_dato(f"3. Celular [{p.get('celular','')}]: ") or p.get("celular", "")
    p["telefono_fijo"]      = ingresar_dato(f"4. Teléfono fijo [{p.get('telefono_fijo','')}]: ") or p.get("telefono_fijo", "")
    p["correo_electronico"] = ingresar_dato(f"5. Correo [{p.get('correo_electronico','')}]: ") or p.get("correo_electronico", "")
    p["fecha_nacimiento"]   = ingresar_dato(f"6. F. Nacimiento [{p.get('fecha_nacimiento','')}]: ") or p.get("fecha_nacimiento", "")
    p["edad"]               = ingresar_dato(f"7. Edad [{p.get('edad','')}]: ") or p.get("edad", "")
    p["estado_civil"]       = ingresar_dato(f"8. Estado civil [{p.get('estado_civil','')}]: ") or p.get("estado_civil", "")
    p["profesion"]          = ingresar_dato(f"9. Profesión [{p.get('profesion','')}]: ") or p.get("profesion", "")
    p["donde_vive"]         = ingresar_dato(f"10. Dónde vive [{p.get('donde_vive','')}]: ") or p.get("donde_vive", "")
    p["barrio"]             = ingresar_dato(f"11. Barrio [{p.get('barrio','')}]: ") or p.get("barrio", "")
    p["ciudad"]             = ingresar_dato(f"12. Ciudad [{p.get('ciudad','')}]: ") or p.get("ciudad", "")
    p["pais"]               = ingresar_dato(f"13. País [{p.get('pais','')}]: ") or p.get("pais", "")
    p["donde_nacio"]        = ingresar_dato(f"14. Dónde nació [{p.get('donde_nacio','')}]: ") or p.get("donde_nacio", "")
    p["donde_crio"]         = ingresar_dato(f"15. Dónde se crió [{p.get('donde_crio','')}]: ") or p.get("donde_crio", "")
    p["nacionalidad"]       = ingresar_dato(f"16. Nacionalidad [{p.get('nacionalidad','')}]: ") or p.get("nacionalidad", "")
    p["informacion_extra"]  = ingresar_dato(f"17. Info adicional [{p.get('informacion_extra','')}]: ") or p.get("informacion_extra", "")
    
    guardar_datos(personas)
    linea()
    lento("  ✅ DATOS ACTUALIZADOS CORRECTAMENTE ✓", 0.05)
    mostrar_detalle(p)
    input("\nPresiona ENTER para volver al menú...")

if __name__ == "__main__":
    ejecutar_modificar()
