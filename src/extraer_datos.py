import pandas as pd
import os

def extraer_excel_a_csv(ruta_archivo, carpeta_salida):
    df = pd.read_excel(ruta_archivo)
    nombre = os.path.splitext(os.path.basename(ruta_archivo))[0]
    salida = os.path.join(carpeta_salida, f"{nombre}.csv")
    df.to_csv(salida, index=False)
    print(f"📤 Extraído: {ruta_archivo} → {salida}")