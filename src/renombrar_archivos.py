import os
import shutil

def renombrar_facturas(carpeta_entrada, carpeta_salida, prefijo="Factura_"):
    os.makedirs(carpeta_salida, exist_ok=True)
    for archivo in os.listdir(carpeta_entrada):
        if archivo.endswith('.pdf'):
            nuevo_nombre = f"{prefijo}{archivo[-12:]}"  # Ejemplo: últimos 12 caracteres
            origen = os.path.join(carpeta_entrada, archivo)
            destino = os.path.join(carpeta_salida, nuevo_nombre)
            shutil.copy2(origen, destino)
            print(f"Renombrado: {archivo} → {nuevo_nombre}")