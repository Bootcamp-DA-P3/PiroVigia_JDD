import sqlite3
import pandas as pd

# 1. Ruta exacta de vuestro CSV traducido al español
ruta_csv = "data/processed/viirs_spain_espanol.csv"
ruta_db = "data/processed/pirovigia.db"

print("Leyendo el archivo CSV en español...")
df = pd.read_csv(ruta_csv)

# 2. Unificar fecha_adquisicion y hora_adquisicion en una columna 'fecha_hora'
# Aseguramos que hora_adquisicion tenga 4 dígitos (ej. 133 -> '0133')
hora_str = df["hora_adquisicion"].astype(str).str.zfill(4)
df["fecha_hora"] = pd.to_datetime(
    df["fecha_adquisicion"].astype(str) + " " + hora_str,
    format="%Y-%m-%d %H%M",
    errors="coerce"
)

# 3. Filtrar falsos positivos estáticos (fábricas/refinerías -> tipo != 0)
# Si preferís guardar todos los registros y filtrarlos luego, comentad las dos líneas siguientes:
filas_antes = len(df)
df = df[df["tipo"] == 0].copy()
print(f"Filtrado de fuentes estáticas (tipo == 0): de {filas_antes} a {len(df)} filas.")

# 4. Crear la base de datos SQLite y guardar la tabla 'focos'
conn = sqlite3.connect(ruta_db)
df.to_sql("focos", conn, if_exists="replace", index=False)

# 5. Crear índices SQL para que Power BI y Streamlit respondan en milisegundos
cursor = conn.cursor()
cursor.execute("CREATE INDEX IF NOT EXISTS idx_fecha_hora ON focos (fecha_hora);")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_fecha ON focos (fecha_adquisicion);")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_coords ON focos (latitud, longitud);")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_confianza ON focos (confianza);")

conn.commit()
conn.close()

print(f"¡Hecho! Base de datos creada en '{ruta_db}' con {len(df)} focos indexados.")
