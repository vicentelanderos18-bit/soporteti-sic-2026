from pathlib import Path
import pandas as pd


def cargar_datos():
    archivo = Path(__file__).parent / 'incidencias.csv'
    datos = pd.read_csv(archivo)
    total_original = len(datos)

    # Limpiamos los textos y las filas repetidas
    columnas = ['categoria', 'prioridad', 'estado', 'problema']
    for columna in columnas:
        datos[columna] = datos[columna].str.strip()
    for columna in ['categoria', 'prioridad', 'estado']:
        datos[columna] = datos[columna].str.capitalize()
    datos = datos.drop_duplicates(subset='id')
    datos['fecha'] = pd.to_datetime(datos['fecha'], errors='coerce')
    datos = datos.dropna(subset=['id', 'fecha', 'categoria', 'prioridad', 'estado', 'problema'])
    datos = datos[datos['problema'] != '']
    return datos, total_original


def filtrar_datos(datos, categoria, prioridad, estado, busqueda):
    resultado = datos.copy()
    if categoria != 'Todas':
        resultado = resultado[resultado['categoria'] == categoria]
    if prioridad != 'Todas':
        resultado = resultado[resultado['prioridad'] == prioridad]
    if estado != 'Todos':
        resultado = resultado[resultado['estado'] == estado]
    if busqueda.strip():
        resultado = resultado[resultado['problema'].str.contains(
            busqueda.strip(), case=False, regex=False, na=False)]
    return resultado
