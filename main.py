# main.py

import pandas as pd
import matplotlib.pyplot as plt
import argparse
import os
import logging
from limpieza_datos import limpiar_columna_importes, estandarizar_columnas

# 📝 Configurar logging
logging.basicConfig(
    filename='logs/analisis.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def cargar_datos(ruta):
    try:
        df = pd.read_csv(ruta, encoding='utf-8')
        logging.info(f'Datos cargados desde {ruta}')
        return df
    except Exception as e:
        logging.error(f'Error al cargar datos: {e}')
        raise

def validar_columnas(df, columnas):
    faltantes = [col for col in columnas if col not in df.columns]
    if faltantes:
        logging.warning(f'Columnas no encontradas: {faltantes}')
        print(f"⚠️ Columnas no encontradas en el archivo: {faltantes}")
    return [col for col in columnas if col in df.columns]

def limpiar_columnas(df, columnas):
    df = estandarizar_columnas(df)
    columnas_validas = validar_columnas(df, columnas)
    for col in columnas_validas:
        df = limpiar_columna_importes(df, col)
        logging.info(f'Columna limpiada: {col}')
    return df

def generar_graficos(df, carpeta):
    os.makedirs(carpeta, exist_ok=True)
    try:
        ventas_por_zona = df.groupby('zona')['importe_venta_total'].sum().sort_values()
        ventas_por_zona.plot(kind='barh', figsize=(8,5), title='Ventas por zona')
        plt.xlabel('Importe total')
        plt.tight_layout()
        plt.savefig(f'{carpeta}/ventas_por_zona.png')
        plt.close()
        logging.info('Gráfico de ventas por zona generado')

        df['margen'] = df['importe_venta_total'] - df['importe_coste_total']
        margen_por_producto = df.groupby('tipo_de_producto')['margen'].sum().sort_values()
        margen_por_producto.plot(kind='barh', figsize=(8,5), title='Margen por tipo de producto')
        plt.xlabel('Margen total')
        plt.tight_layout()
        plt.savefig(f'{carpeta}/margen_por_producto.png')
        plt.close()
        logging.info('Gráfico de margen por producto generado')
    except Exception as e:
        logging.error(f'Error al generar gráficos: {e}')

def exportar_resultados(df, ruta):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    df.to_csv(ruta, index=False)
    logging.info(f'Resultados exportados a {ruta}')

def main():
    parser = argparse.ArgumentParser(description='Análisis de ventas automatizado')
    parser.add_argument('--archivo', type=str, default='data/ventas.csv')
    parser.add_argument('--limpiar', nargs='+', default=['precio_unitario', 'coste_unitario', 'importe_venta_total', 'importe_coste_total'])
    parser.add_argument('--exportar', type=str, default='resultados/resultados_limpios.csv')
    parser.add_argument('--graficos', type=str, default='graficos')

    args = parser.parse_args()

    df = cargar_datos(args.archivo)
    df = limpiar_columnas(df, args.limpiar)
    generar_graficos(df, args.graficos)
    exportar_resultados(df, args.exportar)

    print("✅ Análisis completado. Revisa 'resultados/', 'graficos/' y 'logs/analisis.log'")

if __name__ == '__main__':
    main()