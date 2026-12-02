def extraer_datos_del_texto(texto):
    import re
    datos = {}
    
    # Líneas limpias (sin vacías)
    lineas = [l.strip() for l in texto.split('\n') if l.strip()]
    
    # Nombre completo: buscar línea que tenga nombre + apellido
    patron_nombre = re.compile(r'^([A-ZÁ-Ž][a-zá-ž]+\s+[A-ZÁ-Ž][a-zá-ž\s]+)$')
    for linea in lineas:
        m = patron_nombre.match(linea)
        if m and len(linea) > 8:
            datos["nombre_completo"] = linea
            break
    
    # Si no encontró arriba, buscar después de "TU FINANCIERA"
    if not datos.get("nombre_completo") and len(lineas) >= 2:
        idx_financiera = None
        for i, l in enumerate(lineas):
            if "FINANCIERA" in l.upper():
                idx_financiera = i
                break
        if idx_financiera is not None and idx_financiera + 1 < len(lineas):
            datos["nombre_completo"] = lineas[idx_financiera + 1]
    
    # Cédula: Cta. N° o C.I. o solo números largos
    ci_match = re.search(r'(?:Cta\.|Cta|C\.I|N°)\s*[:#]?\s*([\d\.-]{6,12})', texto, re.IGNORECASE)
    if ci_match:
        datos["numero_cedula"] = ci_match.group(1).replace('.', '').replace('-', '')
    else:
        solo_nums = re.findall(r'\b\d{6,12}\b', texto)
        if solo_nums:
            datos["numero_cedula"] = solo_nums[0]
    
    # Alias / Celular
    alias_match = re.search(r'(?:Alias|Cel|Tel|Celular)[:\s]*(\d[\d\s-]{7,14})', texto, re.IGNORECASE)
    if alias_match:
        datos["celular"] = alias_match.group(1).strip()
    else:
        nums = re.findall(r'\b09\d{7,8}\b', texto)  # Formato Paraguay 0992...
        if nums:
            datos["celular"] = nums[0]
    
    # Empresa / Entidad
    for linea in lineas:
        if "FINANCIERA" in linea.upper() or "BANCO" in linea.upper():
            datos["informacion_extra"] = linea
            break
    
    return datos
