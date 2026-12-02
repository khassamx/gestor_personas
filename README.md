# 📂 Gestor de Información Personal
Sistema modular para guardar y consultar datos personales. Diseñado para Termux (Android).

## 📁 Estructura
- `main.py` — Menú principal
- `guardar.py` — Guardar nuevos registros
- `ver_todas.py` — Lista completa de personas
- `buscar.py` — Buscador por nombre/celular
- `funciones_aux.py` — Recursos compartidos
- `personas.txt` — Archivo de datos (se genera automáticamente)

## ⚠️ Aviso
- **Los datos se guardan localmente** en `personas.txt`
- GitHub sirve de respaldo para el código, **no subas tu archivo personas.txt** por seguridad
- Cada módulo es independiente: podés editar uno sin romper los demás

## 🚀 Instalación en Termux
```bash
pkg update && pkg upgrade -y
pkg install python -y
mkdir gestor_personas
cd gestor_personas
