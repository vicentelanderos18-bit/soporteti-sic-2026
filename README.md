# SoporteTI

Aplicación web para consultar y analizar incidencias de soporte informático. Permite filtrar los registros por categoría, prioridad y estado, además de buscar problemas por palabras clave.

Proyecto final de Samsung Innovation Campus 2026.

## Tecnologías utilizadas

- Python 3.11
- Pandas
- Streamlit

## Instalación y ejecución

Desde la carpeta del proyecto, con Python instalado y el entorno de trabajo activo:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

La aplicación estará disponible en http://localhost:8501.

## Archivos del proyecto

- app.py: interfaz, indicadores y gráficos.
- datos.py: carga, limpieza y filtrado de datos.
- incidencias.csv: registros ficticios de soporte técnico.
- requirements.txt: librerías necesarias.
- pruebas.py: pruebas de limpieza y filtrado.

Para ejecutar las pruebas:

```bash
python pruebas.py
```

## Datos

El archivo CSV contiene 48 registros ficticios. Después de eliminar duplicados y registros inválidos o incompletos con Pandas, quedan 45 registros para el análisis. No se utiliza información personal ni institucional real.

## Autor

![Autor](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=22&duration=3000&color=39FF14&width=500&lines=Vicente+Landeros+Arriagada)

Desarrollo con apoyo de ChatGPT, documentado en la ficha del proyecto.
