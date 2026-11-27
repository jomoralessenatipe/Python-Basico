from pathlib import Path

# 1. Obtener la carpeta donde se encuentra este script
carpeta_principal = Path(__file__).parent

# 2. Nombre del archivo de salida
archivo_salida = carpeta_principal / "Python_Unificado.py"

# 3. Buscar todos los archivos .py en las subcarpetas
archivos_python = sorted(
    carpeta_principal.rglob("*.py")
)

# 4. Crear el archivo unificado
with open(archivo_salida, "w", encoding="utf-8") as archivo_final:

    for archivo in archivos_python:

        # Evitar unir el propio archivo de salida
        if archivo == archivo_salida:
            continue

        # Leer el contenido del programa
        contenido = archivo.read_text(encoding="utf-8")

        # Agregar encabezado para identificar el programa
        archivo_final.write("\n")
        archivo_final.write("#" * 60 + "\n")
        archivo_final.write(f"# Archivo: {archivo.relative_to(carpeta_principal)}\n")
        archivo_final.write("#" * 60 + "\n\n")

        # Agregar el código del programa
        archivo_final.write(contenido)
        archivo_final.write("\n\n")

print("¡Archivos unidos correctamente!")
print(f"Archivo generado: {archivo_salida.name}")