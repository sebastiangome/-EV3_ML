"""Mueve las tablas y los gráficos existentes a una subcarpeta por notebook.
Ejecutar una vez desde la raíz del proyecto: python mover_salidas.py
Usa git mv si el archivo está versionado (conserva el historial)."""
import re, shutil, subprocess
from pathlib import Path

def carpeta_tabla(n):
    return ("01_eda" if n <= 9 else "02_benchmark" if n <= 16 else
            "03_genero_pca" if n <= 24 else "04_optimizacion" if n <= 37 else "05_evaluacion")

def carpeta_grafico(n):
    return ("01_eda" if n <= 7 else "02_benchmark" if n == 8 else
            "03_genero_pca" if n <= 13 else "04_optimizacion" if n <= 17 else "05_evaluacion")

for base, carpeta in [(Path("output/tablas"), carpeta_tabla), (Path("output/graficos"), carpeta_grafico)]:
    if not base.exists():
        continue
    for f in sorted(base.iterdir()):
        m = re.match(r"(\d\d)", f.name)
        if not f.is_file() or not m:
            continue
        destino = base / carpeta(int(m.group(1)))
        destino.mkdir(exist_ok=True)
        if subprocess.run(["git", "mv", str(f), str(destino / f.name)], capture_output=True).returncode != 0:
            shutil.move(str(f), destino / f.name)
        print(f"{base.name}/{f.name} -> {destino.name}")
