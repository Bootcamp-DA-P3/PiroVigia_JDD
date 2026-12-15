
import pandas as pd
from pathlib import Path

# Rutas del proyecto
BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = DATA_DIR / "processed"

# Buscar archivos CSV anuales
csv_files = sorted(DATA_DIR.glob("viirs-jpss1_*_Spain.csv"))

if not csv_files:
    raise FileNotFoundError("No se encontraron archivos CSV")

dataframes = []

# Leer y almacenar cada CSV
for file in csv_files:

    print(f"Leyendo {file.name}...")

    df = pd.read_csv(file)

    # Añadir año de procedencia
    year = int(file.stem.split("_")[1])
    df["source_year"] = year

    dataframes.append(df)

# Unificar todos los DataFrames
df_final = pd.concat(dataframes, ignore_index=True)

# Crear carpeta de salida
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Exportar resultado
output_file = OUTPUT_DIR / "viirs_spain_2018_2025.csv"

df_final.to_csv(output_file, index=False)

# Resumen
print("\n--- RESULTADO ---")
print(f"Archivos procesados: {len(csv_files)}")
print(f"Total de registros: {len(df_final)}")
print(f"Total de columnas: {len(df_final.columns)}")

print("\nRegistros por año:")
print(df_final["source_year"].value_counts().sort_index())

print(f"\nArchivo generado: {output_file}")
