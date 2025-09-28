def limpiar_salida(carpeta):
    for archivo in os.listdir(carpeta):
        os.remove(os.path.join(carpeta, archivo))