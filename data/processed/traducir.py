import pandas as pd

# Ruta exacta donde tienes el archivo en tu carpeta
ruta_entrada = "data/processed/viirs_spain_2018_2025.csv"
ruta_salida = "data/processed/viirs_spain_espanol.csv"

df = pd.read_csv(ruta_entrada)

nuevos_nombres = {
    "latitude": "latitud",
    "longitude": "longitud",
    "bright_ti4": "brillo_ti4",
    "scan": "escaneo",
    "track": "trayectoria",
    "acq_date": "fecha_adquisicion",
    "acq_time": "hora_adquisicion",
    "satellite": "satelite",
    "instrument": "instrumento",
    "confidence": "confianza",
    "version": "version",
    "bright_ti5": "brillo_ti5",
    "frp": "potencia_radiativa",
    "daynight": "dia_noche",
    "type": "tipo",
    "source_year": "anio_origen"
}

df = df.rename(columns=nuevos_nombres)
df.to_csv(ruta_salida, index=False)

print("¡Listo! Archivo guardado en:", ruta_salida)
