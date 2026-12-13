import streamlit as st
from datos import cargar_datos, filtrar_datos

st.set_page_config(page_title='SoporteTI', page_icon='💻', layout='wide')
st.title('💻 SoporteTI')
st.write('Panel de incidencias informáticas')
st.caption('Proyecto educativo · Todos los datos son ficticios.')

datos, total_original = cargar_datos()
st.sidebar.header('Filtros')

# Opciones para buscar incidencias
categoria = st.sidebar.selectbox('Categoría', ['Todas'] + sorted(datos['categoria'].unique().tolist()))
prioridad = st.sidebar.selectbox('Prioridad', ['Todas', 'Alta', 'Media', 'Baja'])
estado = st.sidebar.selectbox('Estado', ['Todos', 'Pendiente', 'En proceso', 'Resuelto'])
busqueda = st.sidebar.text_input('Buscar problema', placeholder='Ej: impresora')

filtrados = filtrar_datos(datos, categoria, prioridad, estado, busqueda)
st.sidebar.caption(f'Filas originales: {total_original} | Filas limpias: {len(datos)}')

# Contamos las incidencias según su estado
pendientes = len(filtrados[filtrados['estado'] == 'Pendiente'])
resueltas = len(filtrados[filtrados['estado'] == 'Resuelto'])
en_proceso = len(filtrados[filtrados['estado'] == 'En proceso'])

c1, c2, c3, c4 = st.columns(4)
c1.metric('Total', len(filtrados))
c2.metric('Pendientes', pendientes)
c3.metric('En proceso', en_proceso)
c4.metric('Resueltas', resueltas)

if filtrados.empty:
    st.info('No hay incidencias con estos filtros. Prueba otras opciones.')
else:
    st.subheader('Incidencias por categoría')
    conteo = filtrados['categoria'].value_counts().sort_index()
    st.bar_chart(conteo)

    st.subheader('Detalle de incidencias')
    tabla = filtrados.sort_values('fecha', ascending=False).copy()
    tabla['fecha'] = tabla['fecha'].dt.strftime('%d/%m/%Y')
    st.dataframe(tabla, hide_index=True, use_container_width=True)

    urgentes = filtrados[(filtrados['prioridad'] == 'Alta') & (filtrados['estado'] != 'Resuelto')]
    st.write(f'Incidencias de prioridad alta sin resolver: **{len(urgentes)}**')

st.caption('Samsung Innovation Campus | Proyecto final de Python y datos')
