# 📂 Gestor de Información Personal
Herramienta local para guardar y consultar datos de personas. Diseñada para ejecutarse en Termux (Android).

## ⚠️ Importante
- **Los datos se guardan localmente** en el archivo `personas.txt`
- No se envía información a ningún servidor
- GitHub se usa solo como respaldo del código, no de tus datos privados
- Mantené tu archivo `personas.txt` seguro y con respaldo propio

## 🚀 Cómo usar en Termux
```bash
# Instalar Python si no lo tenés
pkg update && pkg upgrade -y
pkg install python -y

# Crear carpeta y entrar
mkdir gestor_personas
cd gestor_personas

# Crear el archivo main.py con el código de arriba
# Ejecutar
python main.py
